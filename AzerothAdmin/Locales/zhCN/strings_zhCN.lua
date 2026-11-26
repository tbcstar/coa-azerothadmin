-------------------------------------------------------------------------------------------------------------
--
-- AzerothAdmin Version 3.x
-- AzerothAdmin is a derivative of TrinityAdmin/MangAdmin.
--
-- Copyright (C) 2007 Free Software Foundation, Inc.
-- License GPLv3+: GNU GPL version 3 or later <https://www.gnu.org/licenses/gpl-3.0.en.html>
-- This is free software: you are free to change and redistribute it.
-- There is NO WARRANTY, to the extent permitted by law.
--
-- You should have received a copy of the GNU General Public License
-- along with this program; if not, write to the Free Software
-- Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307  USA
--
-- Repository: https://github.com/superstyro/AzerothAdmin
--
-- Lua Patterns Viewer: https://gitspartv.github.io/lua-patterns/
--
-------------------------------------------------------------------------------------------------------------

local L = LibStub("AceLocale-3.0"):NewLocale("AzerothAdmin-Strings", "zhCN", true, true)
if L then
  local translations = {
    ["ma_GmatchRevision"] = "AzerothCore rev. (%S*)",
    ["ma_GmatchGPS"] = "X: (.*) Y: (.*) Z",
    ["ma_GmatchItem"] = "%|c%x+%|Hitem:(%d+)[^|]*%|h%[(.-)%]%|h%|r",
    ["ma_GmatchQuest"] = ".-(%d+).*%[(.-)%]%|h%|r",
    ["ma_GmatchItemSet"] = "%|c%x+%|Hitemset:(%d+)%|h%[(.-)%]%|h%|r",
    ["ma_GmatchSpell"] = "%|c%x+%|Hspell:(%d+)%|h%[(.-)%]%|h%|r",
    ["ma_GmatchSkill"] = "%|c%x+%|Hskill:(%d+)%|h%[(.-)%]%|h%|r",
    ["ma_GmatchCreature"] = "%|c%x+%|Hcreature_entry:(%d+)%|h%[(.-)%]%|h%|r",
    ["ma_GmatchGameObject"] = "%|c%x+%|Hgameobject_entry:(%d+)%|h%[(.-)%]%|h%|r",
    ["ma_GmatchTele"] = "%|c%x+%|Htele:(.-)%|h%[(.-)%]%|h%|r",
    ["ma_GmatchTeleFound"] = "Locations found are:",
    -- .server info 的输出在本服是中文，模式跟着改成中文；英文原样保留成 _en，供英文服务器或
    -- 还没见过的输出兜底（Core\AzerothAdmin.lua 的 MatchAll 两种都试）。
    ["ma_GmatchUpdateDiff"] = "更新耗时：([%d%.]+)",
    ["ma_GmatchUpdateDiff_en"] = "Update time diff: (.*)",
    ["ma_GmatchUpdateDiffTime"] = "更新耗时：(%d+)",
    ["ma_GmatchUpdateDiffTime_en"] = "Update time diff: (%d+)",
    ["ma_GmatchMean"] = "|%- 平均：(%d+)",
    ["ma_GmatchMean_en"] = "|%- Mean: (%d+)",
    ["ma_GmatchMedian"] = "|%- 中位数：(%d+)",
    ["ma_GmatchMedian_en"] = "|%- Median: (%d+)",
    ["ma_GmatchPercentiles"] = "|%- 百分位（95、99、最大）：(%d+)ms，(%d+)ms，(%d+)ms",
    ["ma_GmatchPercentiles_en"] = "|%- Percentiles %(95, 99, max%): (%d+)ms, (%d+)ms, (%d+)ms",
    ["ma_GmatchNewTicket"] = "New ticket from(.+)",
    ["ma_GmatchTickets"] = ".+Ticket.-:(.*)Created by.-:|cff00ccff (.*)|r.+Created.-:(.*)Last change.-:(.*)",
    ["ma_GmatchAccountInfo"] = "Player(.*) %(guid: (%d+)%) Account: (.*) %(id: (%d+)%) Email: (.*) GMLevel: (%d+) Last IP: (.*) Last login: (.*) Latency: (%d+)ms",
    ["ma_GmatchAccountInfo2"] = "Race: (.*) Class: (.*) Played time: (.*) Level: (%d+) Money: (.*)",
    ["ma_GmatchOnlinePlayers"] = "在线玩家：(%d+)。世界中角色数：(%d+)。",
    ["ma_GmatchOnlinePlayers_en"] = "Connected players: (%d+). Characters in world: (%d+).",
    ["ma_GmatchMaxConnections"] = "连接峰值：(%d+)。",
    ["ma_GmatchMaxConnections_en"] = "Connection peak: (%d+).",
    ["ma_GmatchUptime"] = "服务器运行时间[:：]%s*(.*)",
    ["ma_GmatchUptime_en"] = "Server uptime: (.*)",
    ["ma_GmatchActiveConnections"] = "Active connections.*",

    --linkifier
    ----------====~~GO Target Command Match Text ~~====----------
    ["lfer_GOtargid1"] = "GUID: (%d+) ID: (%d+)",
    ["lfer_GOtargid2"] = "GUID: (%d+) ID: (%d+)",
    ["lfer_GOtargid3"] = "GUID: %1 ID: %2",
    ["lfer_GOtargguid1"] = "GUID: (%d+) ID",
    ["lfer_GOtargguid2"] = "GUID: (%d+) ",
    ["lfer_GOtargguid3"] = "GUID: %1", "%1",
    ["lfer_GOtargxyz1"] = "X: ([%p%d.%d]+) Y: ([%p%d.%d]+) Z: ([%p%d.%d]+) MapId: (%d+)",
    ["lfer_GOtargxyz2"] = "X: ([%p%d.%d]+) Y: ([%p%d.%d]+) Z: ([%p%d.%d]+) MapId: (%d+)",
    ["lfer_GOtargxyz3"] = "X: %1  Y: %2  Z: %3 MapId: %4", "%1 %2 %3 %4",
    ----------====~~ NPC Info Command Match Text ~~====----------
    ["lfer_NPCInfoguid1"] = "GUID: (%d+)%.",
    ["lfer_NPCInfoguid2"] = "GUID: (%d+)%.",
    ["lfer_NPCInfoguid3"] = "GUID: %1.",
    ["lfer_NPCInfoentry1"] = "Entry: (%d+)%.",
    ["lfer_NPCInfoentry2"] = "Entry: (%d+)%.",
    ["lfer_NPCInfoentry3"] = "Entry: %1.",
    ["lfer_NPCInfodisplay1"] = "DisplayID: (%d+)",
    ["lfer_NPCInfodisplay2"] = "DisplayID: (%d+)",
    ["lfer_NPCInfodisplay3"] = "DisplayID: %1.",
    ["lfer_NPCInfodisplay21"] = "%(Native: (%d+)%)",
    ["lfer_NPCInfodisplay22"] = "%(Native: (%d+)%)",
    ["lfer_NPCInfodisplay23"] = "(Native: (%1))",
    ----------====~~ ADD GO Command Match Text ~~====----------
    ["lfer_AddGoguid1"] = "%) %(GUID: (%d+)%)",
    ["lfer_AddGoguid2"] = "%(GUID: (%d+)%)",
    ["lfer_AddGoguid3"] = "(GUID: %1)",
    ["lfer_AddGoid1"] = "Object '(%d+)'",
    ["lfer_AddGoid2"] = "Object '(%d+)'",
    ["lfer_AddGoid3"] = "Object '%1')",
    ["lfer_AddGoxyz1"] = "'([%p%d.%d]+) ([%p%d.%d]+) ([%p%d.%d]+)'",
    ["lfer_AddGoxyz2"] = "'([%p%d.%d]+) ([%p%d.%d]+) ([%p%d.%d]+)'",
    ["lfer_AddGoxyz3"] = "'%1 %2 %3'",
    ----------====~~ GPS Command Match Text ~~====----------
    ["lfer_GPSxyz1"] = "X: ([%p%d.%d]+) Y: ([%p%d.%d]+) Z: ([%p%d.%d]+)",
    ["lfer_GPSxyz2"] = "X: ([%p%d.%d]+) Y: ([%p%d.%d]+) Z: ([%p%d.%d]+)",
    ["lfer_GPSxyz3"] = "X: %1 Y: %2 Z: %3"
  }
  for k,v in pairs(translations) do L[k] = v end
end
