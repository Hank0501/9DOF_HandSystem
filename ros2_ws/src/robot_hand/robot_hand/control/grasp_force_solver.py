"""多指抓取接觸力求解器 (MATLAB main_grasp_analysis 的 Python 版, 使用 qpOASES)

    h_des = pinv(G) @ w_c_des + N @ h ,   N = I - pinv(G) @ G ,   A @ h_des >= b
    QP:  min 1/2 h'h   s.t.  (A N) h >= b - A h_res

力旋量順序 [fx fy fz taux tauy tauz], 接觸座標系 z 軸朝物體內部。
接觸姿態以 pose = [x, y, z, qx, qy, qz, qw] 表示 (tf_OBJ_C, 單位四元數, 純量在最後)。

熱啟動說明:
    qpOASES 的 python hotstart 只能更新向量 (g, lb, ub, lbA, ubA), 不能更新矩陣。
    而 G 隨 pose 改變, QP 的約束矩陣 A*N 也跟著變, 所以:
      - 第一次、上一次失敗、或 G 與上一次不同  -> 冷啟動 (init)
      - G 與上一次完全相同 (只有 w_c_des 改變)   -> 熱啟動 (hotstart, 只更新 lbA)

用法:
    solver = GraspForceSolver(contacts, n_edge=8, f_min=0.1, verbose=True)
    res = solver.solve(w_c_des, pose_list=new_pose_list)   # 約 5 Hz 重複呼叫
    if res.success:
        h1 = res.h_des_list[0]     # 第 1 根手指 (接觸座標系) 的期望接觸力
"""

import time
import warnings
from dataclasses import dataclass, field

import numpy as np
from qpoases import PyQProblem as QProblem
from qpoases import PyOptions as Options
from qpoases import PyPrintLevel as PrintLevel

_INF = 1e20


def skew3(p):
    p = np.asarray(p, dtype=float).ravel()
    return np.array([[0.0, -p[2], p[1]], [p[2], 0.0, -p[0]], [-p[1], p[0], 0.0]])


def quat_to_rot(q):
    """q = [qx, qy, qz, qw] -> 3x3 旋轉矩陣 (會自動正規化)"""
    q = np.asarray(q, dtype=float).ravel()
    nq = np.linalg.norm(q)
    if nq < 1e-12:
        raise ValueError("四元數範數為 0")
    x, y, z, w = q / nq
    return np.array(
        [
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
        ]
    )


def get_B_cont(contact_type):
    """依接觸類型回傳選擇矩陣 B_cont (6 x dim)"""
    t = str(contact_type).strip().lower()
    if t == "fric_point":  # h = [fx fy fz]
        return np.vstack([np.eye(3), np.zeros((3, 3))])
    if t == "soft_point":  # h = [fx fy fz tauz]
        B = np.zeros((6, 4))
        B[0, 0] = B[1, 1] = B[2, 2] = 1.0
        B[5, 3] = 1.0
        return B
    if t == "surface":  # h = [fx fy fz taux tauy tauz]
        return np.eye(6)
    raise ValueError(
        f'未知的接觸類型 "{contact_type}" ' f"(可用: fric_point, soft_point, surface)"
    )


@dataclass
class GraspResult:
    success: bool = False  # QP 求解成功且約束成立 (False 時 h_des 僅為 pinv 解, 不可信)
    status: str = ""  # 狀態說明 (字串)
    qp_ret: int = 0  # qpOASES 回傳碼 (0 = 成功), 無 QP 時為 0 或 -1
    h_des: np.ndarray = None  # 完整 h_des (n,)
    h_des_list: list = field(default_factory=list)  # 每根手指的 h_des_i (依 idx 切出)
    h_res: np.ndarray = None  # pinv(G) @ w_c_des
    h_int: np.ndarray = None  # N @ h (內力)
    G: np.ndarray = None  # 本次使用的 G
    in_range: bool = True  # w_c_des 是否在 range(G) 內
    residual: float = 0.0  # ||G h_des - w_c_des||
    slack: np.ndarray = None  # A h_des - b
    min_slack: float = 0.0
    nullity: int = 0
    n_iter: int = 0  # qpOASES 使用的 working set 重算次數
    warm_started: bool = False  # 本次是否用熱啟動求得
    solve_time: float = 0.0  # 秒


class GraspForceSolver:
    """
    contacts: list of dict, 每個接觸:
        'pose'   (可省略) [x, y, z, qx, qy, qz, qw]  tf_OBJ_C, 第一次 solve 前必須設定
        'type'   'fric_point' | 'soft_point' | 'surface'
        'B'      (可選) 6xk, 有給則覆蓋 type (k = 3/4/6)
        'mu'     摩擦係數
        'gamma'  扭轉摩擦係數 (soft_point / surface 需要)
    """

    def __init__(
        self, contacts, n_edge=8, f_min=0.1, verbose=False, max_wsr=200, slack_tol=1e-6
    ):
        self.verbose = verbose
        self.n_edge = int(n_edge)
        self.max_wsr = int(max_wsr)
        self.slack_tol = slack_tol
        if self.n_edge < 3:
            raise ValueError("n_edge 必須 >= 3")

        if f_min < 0:
            warnings.warn(f"f_min = {f_min} < 0, 已改為 0")
            f_min = 0.0
        elif f_min == 0:
            self._log("注意: f_min = 0, 允許接觸法向力為 0 (建議 f_min > 0)")
        self.f_min = float(f_min)

        self.m = len(contacts)
        if self.m < 1:
            raise ValueError("至少需要一個接觸")

        self.contacts = [dict(c) for c in contacts]
        self.pose_list = []
        self.B_list = []
        self.idx = []  # idx[i]: h_i 在 h 中的索引 (np.ndarray)
        col = 0
        for i, c in enumerate(self.contacts):
            pose0 = c.get("pose")  # 可省略, 之後用 set_pose / solve(pose_list=...) 給
            self.pose_list.append(None if pose0 is None else self._check_pose(pose0, i))
            if c.get("B") is not None:
                B = np.asarray(c["B"], dtype=float)
                if B.ndim != 2 or B.shape[0] != 6:
                    raise ValueError(f'contact[{i}]["B"] 必須是 6 列')
            else:
                if not c.get("type"):
                    raise ValueError(f"contact[{i}] 需要提供 type 或 B")
                B = get_B_cont(c["type"])
            self.B_list.append(B)
            dim = B.shape[1]
            self.idx.append(np.arange(col, col + dim))
            col += dim
        self.n = col

        # A, b 與 pose 無關, 只建一次
        self.A, self.b, self.row_labels = self._build_constraints()
        self.n_con = self.A.shape[0]

        # QP 固定部分
        self._H = np.eye(self.n)
        self._g = np.zeros(self.n)
        self._lb = -_INF * np.ones(self.n)
        self._ub = _INF * np.ones(self.n)
        self._ubA = _INF * np.ones(self.n_con)

        # 熱啟動狀態
        self._qp = None
        self._need_cold = True
        self._hot_ok = True  # hotstart 介面是否可用
        self._G_prev = None  # 上一次冷啟動時使用的 G
        self._last_nullity = None

        self._log(
            f"接觸數 m={self.m}, h 維度 n={self.n}, 約束列數={self.n_con}, "
            f"idx={[list(map(int, k)) for k in self.idx]}"
        )

    # ------------------------------------------------------------ 公開介面
    def set_pose(self, i, pose):
        """更新第 i 個接觸的 tf_OBJ_C, pose = [x,y,z,qx,qy,qz,qw]"""
        self.pose_list[i] = self._check_pose(pose, i)

    def set_pose_list(self, pose_list):
        if len(pose_list) != self.m:
            raise ValueError(
                f"pose_list 長度 {len(pose_list)} 與接觸數 {self.m} 不一致"
            )
        for i, pose in enumerate(pose_list):
            self.set_pose(i, pose)

    def set_min_normal_force(self, value: float):
        """Update only the normal lower bounds, including for hot starts."""
        if not np.isfinite(value) or value < 0:
            raise ValueError("Minimum normal force must be finite and nonnegative")
        self.b[self._normal_rows] = value
        self.f_min = float(value)

    def reset_warm_start(self):
        """強制下一次求解使用冷啟動"""
        self._need_cold = True

    def build_G(self):
        """依目前 pose_list 建立 G (6 x n)"""
        missing = [i for i, p in enumerate(self.pose_list) if p is None]
        if missing:
            raise ValueError(
                f"接觸 {missing} 尚未設定 pose, "
                f"請先 set_pose / set_pose_list, 或在 solve(pose_list=...) 提供"
            )
        cols = []
        for pose, B in zip(self.pose_list, self.B_list):
            p = pose[:3]
            R = quat_to_rot(pose[3:])
            Ad = np.zeros((6, 6))
            Ad[:3, :3] = R
            Ad[3:, :3] = skew3(p) @ R
            Ad[3:, 3:] = R
            cols.append(Ad @ B)
        return np.hstack(cols)

    def solve(self, w_c_des, pose_list=None):
        """求期望接觸力. pose_list 若給定則先更新所有接觸的 pose.
        回傳 GraspResult, 使用者須檢查 .success"""
        t0 = time.perf_counter()
        if pose_list is not None:
            self.set_pose_list(pose_list)
        w = np.asarray(w_c_des, dtype=float).ravel()
        if w.size != 6:
            raise ValueError("w_c_des 必須是 6 維")

        n = self.n
        G = self.build_G()

        # SVD pinv / rank
        U, s, Vt = np.linalg.svd(G, full_matrices=False)
        tol = max(G.shape) * np.finfo(float).eps * (s.max() if s.size else 0.0)
        r = int(np.sum(s > tol))
        G_pinv = (Vt[:r].T / s[:r]) @ U[:, :r].T
        N = np.eye(n) - G_pinv @ G
        h_res = G_pinv @ w
        nullity = n - r

        res = GraspResult(G=G, h_res=h_res, nullity=nullity)
        res.in_range = bool(
            np.linalg.norm(G @ h_res - w) <= 1e-8 * max(1.0, np.linalg.norm(w))
        )

        rhs = self.b - self.A @ h_res  # 需滿足 (A N) h >= rhs
        h = np.zeros(n)
        ret = 0
        success_qp = True

        if nullity == 0:
            self._need_cold = True  # 沒跑 QP, 內部 QP 物件已過時
            if not np.all(rhs <= 1e-9):
                success_qp = False
                ret = -1
        else:
            A_qp = np.ascontiguousarray(self.A @ N)
            lbA = np.ascontiguousarray(rhs)
            ok, ret, x, nwsr, warm = self._run_qp(A_qp, lbA, G, nullity)
            res.n_iter, res.warm_started = nwsr, warm
            if ok:
                h = x
            else:
                success_qp = False

        h_int = N @ h
        h_des = h_res + h_int
        slack = self.A @ h_des - self.b

        res.h_int = h_int
        res.h_des = h_des
        res.h_des_list = [h_des[k].copy() for k in self.idx]
        res.slack = slack
        res.min_slack = float(slack.min())
        res.residual = float(np.linalg.norm(G @ h_des - w))
        res.qp_ret = int(ret)
        res.success = bool(success_qp and res.min_slack >= -self.slack_tol)
        if not res.success:
            self._need_cold = True  # 失敗後下一次回到冷啟動

        if res.success:
            res.status = "OK"
            if not res.in_range:
                res.status = "OK (注意: w_c_des 不在 range(G) 內, 為最小二乘解)"
        elif not success_qp:
            res.status = (
                f"QP 無可行解或求解失敗 (ret={ret}), h_des 僅為 pinv 解, 不保證滿足約束"
            )
        else:
            res.status = f"QP 回報成功但約束被違反 (min slack={res.min_slack:.3g})"

        res.solve_time = time.perf_counter() - t0

        if self.verbose:
            mode = "熱啟動" if res.warm_started else "冷啟動"
            self._log(
                f'[{"成功" if res.success else "失敗"}] {mode}, ret={res.qp_ret}, '
                f"iter={res.n_iter}, rank={r}, nullity={nullity}, "
                f"min slack={res.min_slack:.4g}, 殘差={res.residual:.3g}, "
                f"{res.solve_time * 1e3:.2f} ms"
            )
            if not res.in_range:
                self._log("警告: w_c_des 不在 range(G) 內")
            if not res.success:
                self._log("警告: " + res.status)
            for i, hi in enumerate(res.h_des_list):
                self._log(
                    f"  h_des_{i + 1} = {np.array2string(hi, precision=4, suppress_small=True)}"
                )
        return res

    # ------------------------------------------------------------ 內部
    def _run_qp(self, A_qp, lbA, G, nullity):
        """回傳 (ok, ret, x, nwsr_used, warm_started)"""
        x = np.zeros(self.n)

        # G 改變 (或 nullity 改變) -> QP 矩陣改變 -> 熱啟動不適用
        G_changed = (
            self._G_prev is None
            or self._G_prev.shape != G.shape
            or not np.allclose(G, self._G_prev, rtol=0.0, atol=1e-12)
            or nullity != self._last_nullity
        )

        # ---- 熱啟動: 矩陣不變, 只更新 lbA ----
        if (
            not self._need_cold
            and self._qp is not None
            and self._hot_ok
            and not G_changed
        ):
            nwsr = np.array([self.max_wsr])
            try:
                ret = self._qp.hotstart(
                    self._g, self._lb, self._ub, lbA, self._ubA, nwsr
                )
            except TypeError:
                self._hot_ok = False
                warnings.warn(
                    "此 qpOASES python 介面的 hotstart 簽名不符, 之後一律冷啟動"
                )
                ret = -999
            if ret == 0:
                self._qp.getPrimalSolution(x)
                return True, 0, x, int(nwsr[0]), True
            self._log(f"熱啟動失敗 (ret={ret}), 改用冷啟動重試")

        # ---- 冷啟動 ----
        self._qp = QProblem(self.n, self.n_con)
        opts = Options()
        opts.printLevel = PrintLevel.NONE
        self._qp.setOptions(opts)
        nwsr = np.array([self.max_wsr])
        # qpOASES keeps a shallow reference to A across hot starts.
        # Retain its NumPy storage until this QProblem is replaced.
        self._qp_matrix = A_qp
        ret = self._qp.init(
            self._H, self._g, self._qp_matrix, self._lb, self._ub, lbA, self._ubA, nwsr
        )
        if ret == 0:
            self._qp.getPrimalSolution(x)
            self._need_cold = False
            self._G_prev = G.copy()
            self._last_nullity = nullity
            return True, 0, x, int(nwsr[0]), False
        self._need_cold = True
        self._qp = None
        self._G_prev = None
        return False, int(ret), x, int(nwsr[0]), False

    def _check_pose(self, pose, i):
        if pose is None:
            raise ValueError(f"contact[{i}] 缺少 pose")
        pose = np.array(pose, dtype=float).ravel()
        if pose.size != 7:
            raise ValueError(f"contact[{i}].pose 必須是 7 維 [x,y,z,qx,qy,qz,qw]")
        if not np.all(np.isfinite(pose)):
            raise ValueError(f"contact[{i}].pose 含有 NaN/Inf")
        nq = np.linalg.norm(pose[3:])
        if nq < 1e-12:
            raise ValueError(f"contact[{i}].pose 的四元數範數為 0")
        if abs(nq - 1.0) > 1e-3:
            warnings.warn(f"contact[{i}] 四元數範數 = {nq:.4g}, 計算時會自動正規化")
        return pose

    def _build_constraints(self):
        n_edge = self.n_edge
        theta_mid = (np.arange(1, n_edge + 1) - 0.5) * 2 * np.pi / n_edge
        blocks, rhs_all, labels = [], [], []
        for i, (c, B) in enumerate(zip(self.contacts, self.B_list)):
            dim = B.shape[1]
            if dim not in (3, 4, 6):
                raise ValueError(f"contact[{i}] 的 B 欄數為 {dim}, 僅支援 3/4/6")
            mu = c.get("mu")
            if mu is None or not mu > 0:
                raise ValueError(f'contact[{i}]["mu"] 必須 > 0')

            rows, rhs, lab = [], [], []
            r = np.zeros(dim)
            r[2] = 1.0
            rows.append(r)
            rhs.append(self.f_min)
            lab.append(f"C{i + 1}: fz >= f_min")

            for k in range(n_edge):
                r = np.zeros(dim)
                r[0] = -np.cos(theta_mid[k])
                r[1] = -np.sin(theta_mid[k])
                r[2] = mu * np.cos(np.pi / n_edge)
                rows.append(r)
                rhs.append(0.0)
                lab.append(f"C{i + 1}: cone face {k + 1}")

            if dim >= 4:
                gamma = c.get("gamma")
                if gamma is None or not gamma > 0:
                    raise ValueError(
                        f"contact[{i}] 需要 gamma > 0 (soft / surface 接觸)"
                    )
                for sgn, txt in ((-1.0, "-"), (+1.0, "+")):
                    r = np.zeros(dim)
                    r[2] = gamma
                    r[dim - 1] = sgn
                    rows.append(r)
                    rhs.append(0.0)
                    lab.append(f"C{i + 1}: gamma*fz {txt} tauz >= 0")

            blocks.append(np.array(rows))
            rhs_all.append(np.array(rhs))
            labels.extend(lab)

        n_rows = sum(blk.shape[0] for blk in blocks)
        A = np.zeros((n_rows, self.n))
        # The first row of each contact block is its normal force bound.
        self._normal_rows = []
        r0 = 0
        for blk, k in zip(blocks, self.idx):
            self._normal_rows.append(r0)
            A[r0 : r0 + blk.shape[0], k] = blk
            r0 += blk.shape[0]
        return A, np.concatenate(rhs_all), labels

    def _log(self, msg):
        if self.verbose:
            print("[GraspForceSolver]", msg)


if __name__ == "__main__":
    a, b = 3.0, 1.35  # mm
    contacts = [
        # R = I
        dict(type="soft_point", mu=0.5, gamma=0.1, pose=[0, -a, -b, 0, 0, 0, 1]),
        # R = Ry(180 deg) = diag(-1, 1, -1)
        dict(type="soft_point", mu=0.5, gamma=0.1, pose=[0, -a, b, 0, 1, 0, 0]),
    ]
    solver = GraspForceSolver(contacts, n_edge=8, f_min=0.1, verbose=True)
    w = np.zeros(6)

    res = solver.solve(w)  # 第一次: 冷啟動
    res = solver.solve(w + np.array([0.05, 0, 0, 0, 0, 0]))  # pose 不變: 熱啟動
    res = solver.solve(
        w, pose_list=[[0, -a, -b, 0, 0, 0, 1], [0, -a, b + 0.01, 0, 1, 0, 0]]
    )  # pose 變了: 冷啟動
    if not res.success:
        print("求解失敗:", res.status)
