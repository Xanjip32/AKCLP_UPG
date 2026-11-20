"""DVF-ACLP upgrade - editable parameters (all mm, kg, N).
Coordinate system (printer): origin on bed axis, Z=0 = underside of the bottom
corner pieces, +Z up. Tower A = front-left, B = front-right, C = rear (Klipper).
PROV = provisional: value not measured on the real printer. See README 'Measure list'.
"""
import math

# ---------- frame (from Thingiverse 2965780 frame model, +-0.5 mm) ----------
TOWER_R        = 196.1   # bed axis -> tower extrusion centre       (model)  PROV
RAIL_OUTER_D   = 124.0   # bed axis -> outer face of horizontal 2020   (model)  PROV
EXTR           = 20.0    # 2020 profile
RAIL_Z         = (10.0, 50.0)  # centres of the two lower horizontals (model). DV skirts assume 45 c-c!  PROV
CORNER_H       = 60.0    # bottom corner height (model)
CORNER_NOSE_D  = 210.6   # bed axis -> outermost point of bottom corner nose (model)
VERT_TOP_Z     = 682.0   # top of verticals / top corners (model)   PROV (DV README assumes 720 mm verticals)
TOP_CORNER_H   = 20.0
TOP_RAIL_Z     = 672.0   # centre of top horizontal (model)
BED_Z_TOP      = 66.2    # top of bed plate (model)
SLOT_W         = 6.2     # 2020 slot opening                         PROV
SLOT_LIP       = 1.8     # 2020 slot lip thickness                   PROV
SLOT_DEPTH     = 6.0     # slot depth below face (to T-cavity)       PROV
TOWER_ANG      = {"A": 210.0, "B": 330.0, "C": 90.0}   # deg, direction of each tower from bed axis

# ---------- existing printed parts ----------
SKIRT_LEN      = 114.1
SKIRT_H        = 66.0
SKIRT_D        = 20.0
SKIRT_HALF_SPAN= 113.8   # side midpoint -> corner end of skirt (2 skirts + logo tabs = 227.6)
SKIRT_BOSS_H   = (11.1, 56.1)   # boss heights measured on the printed skirt STL
SKIRT_BOTTOM_Z = RAIL_Z[0] - SKIRT_BOSS_H[0]   # lower skirt boss sits on lower rail centre
# skirt end cross-section (h = height from skirt bottom, d = outward from rail face)
SKIRT_PROFILE = [(0,0),(0,5.3),(4,11),(4,20),(66,20),(66,0),(61,0),(60.6,4.9),(59.2,8.1),
                 (56.5,10.9),(52.9,12.6),(50,13),(16,13),(11.6,12.1),(7.9,9.4),(5.6,5.7),(5,0.4),(5,0)]

# golf ball foot (Thingiverse 2767711 v2)
FOOT_PLATE_T   = 5.0
FOOT_CUP_OD    = 52.0
FOOT_CUP_H     = 36.0    # plate underside -> cup rim
FOOT_BALL_D    = 40.0    # practice foam ball (cup ID 40)            PROV
FOOT_BALL_SEAT = 14.0    # cup floor height above plate top face
FOOT_HOLE_SPAN = 77.7
FOOT_HOLE_ROW_D= 135.4   # bed axis -> foot screw row (aligned to corner holes, model)   PROV
FOOT_RISER     = 0.0     # optional printed riser between corner and foot (see golf_riser part)
def floor_z():
    """Floor Z relative to corner underside: foot plate face sits on the corner, the cup hangs
    down, ball seats on the cup floor (14 mm below the plate face) and touches the floor."""
    return -(FOOT_RISER + FOOT_BALL_SEAT + FOOT_BALL_D)      # default -54 mm   PROV: measure!

# ---------- clearances ----------
CLR_FIT   = 0.4   # printed part against frame / printed part
CLR_GAP   = 0.5   # visible seam gap between covers and skirts
CLR_MOVE  = 3.0   # minimum to anything that moves

# ---------- lower corner cover ----------
CC_NOSE_D   = CORNER_NOSE_D + 1.0      # back face of nose facet
CC_BOSS_ALONG = 134.0                  # boss position along side (rail still under it)
CC_KEY = True                          # slot key rib behind each boss (locates in 2020 slot)

# ---------- print volume (Kossel Linear Plus) ----------
BED_PRINT_D = 230.0
BED_PRINT_H = 300.0

# ---------- vertical tower covers ----------
TC_Z0        = SKIRT_BOTTOM_Z + SKIRT_H + 0.5      # sits on top of lower corner cover
TC_Z1        = VERT_TOP_Z - TOP_CORNER_H - 0.5     # stops under top corner / top cap
TC_SECTIONS  = 3
TC_WALL      = 2.0
TC_NOSE_OUT  = 12.0      # nose protrudes beyond outer face of tower 2020
TC_BACK_END  = 3.2       # side walls stop this far outside the inner (rail) face -> carriage clearance
TC_PLUG      = 10.0      # joint plug length
TC_CLIP_PITCH= 50.0
TC_CLIP_LEN  = 12.0
# arrow clip into 2020 outer slot (tuned by clip coupon; default = coupon variant 3)
CLIP_NECK_HALF = 2.4     # neck half width (slot opening/2 = 3.1)
CLIP_BARB_OVER = 0.8     # barb overlap behind slot lip, each side
CLIP_GAP       = 1.6     # gap between the two prongs
CLIP_DEPTH     = 4.6     # prong length below the outer face

# ---------- top trim (V1) ----------
TOP_Z0       = VERT_TOP_Z - TOP_CORNER_H          # 662: bottom of top band (= top of tower covers + 0.5)
TOP_ROOF_GAP = 6.0                                 # roof underside above top corner (screw heads, idler bolts)
TOP_ROOF_T   = 3.0
TOP_H        = TOP_CORNER_H + TOP_ROOF_GAP + TOP_ROOF_T   # 29
# top band profile (h,d): skin 3, 45-deg lower chamfer like the DV top skirts
TOP_PROFILE  = [(0,0),(0,12),(8,20),(TOP_H-3,20),(TOP_H,17),(TOP_H,0),(TOP_H-3,0),(TOP_H-3,15.5),
                (TOP_H-4.5,17),(8.6,17),(3,11.4),(3,0)]
CAP_ALONG    = 132.0      # cap side segments run from the nose back to this distance from side midpoint
FASCIA_CLIPS = (35.0, 95.0)   # clip positions along each fascia half (from side midpoint)

# ---------- spool tower (V2) ----------
SPOOL_D      = 200.0
SPOOL_W      = 70.0
SPOOL_BORE   = 52.0       # min supported 38 (hub cone range 38-80)
SPOOL_MAX_KG = 1.3        # filament 1.0 + empty spool ~0.3
SPOOL_R_IN   = 75.0       # inner flange radius from bed axis
SPIDER_H     = 16.0       # spoke height on top of rail
POST_OD      = 44.0
AXLE_CLEAR   = 12.0       # spool rim above anything below
ROD_D        = 8.0        # M8 threaded rod (steel 4.6 or better)

# ---------- effector / E3D V6 / probe ----------
EFF_T        = 7.0      # plate thickness (also probe clip grip)
EFF_JOINT_R  = 30.0     # effector centre -> ball-stud axis     PROV (repo DV effector value, measure stock effector)
EFF_JOINT_SP = 46.0     # ball centre spacing                   PROV
EFF_BLOCK    = 10.0     # joint block section
ARM_L        = 269.0    # stock arm length (ball centre to ball centre)   PROV
CARR_JOINT_R = 164.5    # bed axis -> carriage ball-joint line   PROV (Klipper delta_radius + EFF_JOINT_R)
# E3D V6 (E3D drawing values; verify on your hotend)
V6_TOP_COLLAR = (16.0, 3.7); V6_GROOVE = (12.0, 6.0); V6_LOW_COLLAR = (16.0, 3.0)
V6_SINK_D = 22.3; V6_SINK_L = 26.0; V6_TOTAL = 62.3          # top of mount -> nozzle tip
V6_BLOCK = (23.0, 16.0, 11.5); V6_BLOCK_OFF = 4.5            # heater block, offset of block centre from nozzle axis (+X)
V6_SOCK  = 1.0                                               # silicone sock thickness
# microswitch (20 x 10 x 6.4, KW10/SS-5 type)       PROV: measure your switch
SW_L, SW_H, SW_T = 20.0, 10.2, 6.4
SW_HOLE_D, SW_HOLE_SP, SW_HOLE_Y = 2.35, 9.5, 2.9           # hole y from the terminal edge
SW_LEVER_DROP = 2.0       # lever tip below body edge at the trigger point (roller/hinge lever)
PROBE_DEPLOY  = 3.0       # trigger point below nozzle tip when deployed (target), adjust +-2.5 with slots
PROBE_SIDE_ANG = 270.0    # plate edge used for the probe clip (front edge, between towers A and B)
HOT_CLEAR_MIN = 8.0       # PETG parts to heater block (with sock)
HOT_CLEAR_ASA = 4.5       # ASA/ABS shroud + duct tip to heater block (with sock)
PROBE_CLIP_W  = 12.0      # probe clip width: must fit between the two arm ball cups on the front edge
PROBE_ARM_W   = 17.0      # probe arm width below the plate (switch holes 9.5 apart + slots)

# ---------- PSU + inlet ----------
PSU_L, PSU_W, PSU_H = 215.0, 115.0, 50.0    # generic 12 V box PSU (S-360-12 class)       PROV: model number?
PSU_CENTER   = (0.0, -8.0)                  # plan position, long axis along Y (towards tower C), terminals at the C (+Y) end
PSU_TERM_END = +1
PSU_FAN_DOWN_CLEAR = 15.0                   # free air under the fan face (fan faces the floor)   PROV: PSU manual
PSU_SCREW    = 4.0                          # M4 into the PSU base
PSU_SCREW_ENGAGE_MAX = 4.0                  # max penetration into the PSU case (typical generic spec) PROV
STRAP_W, STRAP_T = 26.0, 10.0
STRAP_Y      = (12.0, 80.0)                  # strap lines (Y). Straps slide along the rail slots: move them onto your PSU base-hole rows
GOLF_RISER   = 22.0                         # printed riser between corner and golf foot (needed for PSU clearance)
# IEC C14 inlet + fuse + switch module, screw flange (from repo README)       PROV: part number?
INLET_CUT    = (48.0, 28.0); INLET_HOLE_SP = 40.0; INLET_FLANGE = (56.0, 32.0); INLET_BODY_DEPTH = 30.0
INLET_SIDE   = "BC"   # inlet bracket shares the two rail T-nut screws of strap 2 (B-C end); face flush with skirt front
