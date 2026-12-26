-- Bruno's Tallbird Pocket
-- Um espaço de equipamento a mais, que só aceita ovo de tallbird.

local _G = GLOBAL
local EQUIPSLOTS = _G.EQUIPSLOTS

local ATLAS = "images/tallbird_pocket.xml"

Assets =
{
    Asset("ATLAS", ATLAS),
    Asset("IMAGE", "images/tallbird_pocket.tex"),
}

EQUIPSLOTS.TALLBIRD_POCKET = "tallbird_pocket"

--------------------------------------------------------------------------
-- Ovo inteiro e ovo rachado (chocando). O cozido é só comida e fica de fora.

local function SemInfluenciaNaSanidade()
    return 0 -- um item equipado e molhado tira sanidade; o ovo guardado não deve
end

for _, prefab in ipairs({ "tallbirdegg", "tallbirdegg_cracked" }) do
    AddPrefabPostInit(prefab, function(inst)
        if not _G.TheWorld.ismastersim or inst.components.equippable ~= nil then
            return
        end
        inst:AddComponent("equippable")
        inst.components.equippable.equipslot = EQUIPSLOTS.TALLBIRD_POCKET
        inst.components.equippable.GetDapperness = SemInfluenciaNaSanidade
    end)
end

--------------------------------------------------------------------------
-- Barra do inventário: desenha o espaço e alarga o fundo para caber.

AddClassPostConstruct("widgets/inventorybar", function(self)
    local modo = _G.TheNet:GetServerGameMode()
    if modo == "quagmire" or modo == "lavaarena" then
        return
    end

    self:AddEquipSlot(EQUIPSLOTS.TALLBIRD_POCKET, ATLAS, "tallbird_pocket.tex")

    local Rebuild = self.Rebuild
    self.Rebuild = function(self, ...)
        Rebuild(self, ...)
        local espacos = self.owner.replica.inventory:GetNumSlots() + #self.equipslotinfo
        local fator = 1 + 1 / math.max(espacos, 1)
        for _, fundo in ipairs({ self.bg, self.bgcover }) do
            local x, y, z = fundo:GetLooseScale()
            fundo:SetScale(x * fator, y, z)
        end
    end
end)
