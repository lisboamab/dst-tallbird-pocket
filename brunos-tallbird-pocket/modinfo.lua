name = "Bruno's Tallbird Pocket"
version = "1.0.0"
author = "lisboamab"

-- Sem acentos para o Mod Uploader, que os estraga. No jogo ("locale" existe) vale a versao de baixo.
description = [[
Um espaco extra no inventario, exclusivo para um ovo de tallbird.

Arraste o ovo ate o espaco ou clique nele com o botao direito.
]]

if locale ~= nil then
    description = [[
Um espaço extra no inventário, exclusivo para um ovo de tallbird.

Arraste o ovo até o espaço ou clique nele com o botão direito.
]]
end

forumthread = ""
api_version = 10

dst_compatible = true
dont_starve_compatible = false
reign_of_giants_compatible = false
shipwrecked_compatible = false

client_only_mod = false
all_clients_require_mod = true

icon_atlas = "modicon.xml"
icon = "modicon.tex"

server_filter_tags = { "tallbird pocket", "inventory" }
