local mime_types = {
	svg = "image/svg+xml",
	png = "image/png",
	pdf = "application/pdf",
}

local chrome_candidates = {
	"/usr/local/bin/chrome",
	"/usr/local/bin/chromium",
	"/usr/bin/chromium",
	"/usr/bin/google-chrome-stable",
	"/usr/bin/google-chrome",
	"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
}

local function find_chrome()
	local env_bin = os.getenv("PUPPETEER_EXECUTABLE_PATH")
	if env_bin and env_bin ~= "" then
		local f = io.open(env_bin, "r")
		if f then
			f:close()
			return env_bin
		end
	end
	for _, path in ipairs(chrome_candidates) do
		local f = io.open(path, "r")
		if f then
			f:close()
			return path
		end
	end
	return nil
end

local function write_file(path, content)
	local f = assert(io.open(path, "wb"))
	f:write(content)
	f:close()
end

local function read_file(path)
	local f = assert(io.open(path, "rb"))
	local data = f:read("*all")
	f:close()
	return data
end

function CodeBlock(block)
	if not block.classes:includes("mermaid") then
		return nil
	end

	local fmt = os.getenv("MERMAID_FILTER_FORMAT") or "svg"
	local loc = os.getenv("MERMAID_FILTER_LOC") or "inline"
	local cfg = os.getenv("MERMAID_CONFIG_FILE")

	local data = pandoc.system.with_temporary_directory("mermaid", function(tmpdir)
		local sep = package.config:sub(1, 1)
		local inp = tmpdir .. sep .. "input.mmd"
		local out = tmpdir .. sep .. "output." .. fmt
		local pcfg = tmpdir .. sep .. "puppeteer.json"

		write_file(inp, block.text)

		local puppeteer = { args = { "--no-sandbox", "--disable-setuid-sandbox" } }
		local chrome = find_chrome()
		if chrome then
			puppeteer.executablePath = chrome
		end
		write_file(pcfg, pandoc.json.encode(puppeteer))

		local args = { "-i", inp, "-o", out, "-b", "transparent", "-p", pcfg }
		if cfg and cfg ~= "" then
			local f = io.open(cfg, "r")
			if f then
				f:close()
				table.insert(args, "-c")
				table.insert(args, cfg)
			end
		end

		pandoc.pipe("mmdc", args, "")
		return read_file(out)
	end)

	if fmt == "svg" and loc == "inline" and FORMAT:match("html") then
		return pandoc.RawBlock("html", '<div class="mermaid-diagram">' .. data .. "</div>")
	end

	local fname = pandoc.sha1(block.text) .. "." .. fmt
	pandoc.mediabag.insert(fname, mime_types[fmt] or "application/octet-stream", data)
	return pandoc.Para({ pandoc.Image({}, fname) })
end
