"""Command discovery and detailed usage for the ww CLI."""

COMMAND_GROUPS = {
    "System and networking": (
        "system",
        "linux",
        "macos",
        "host",
        "memory",
        "proc",
        "network",
        "clash",
        "display",
        "appearance",
        "keyboard",
        "alarm",
        "ghostty",
        "headphone",
        "pi",
        "proxy",
        "sync",
    ),
    "Development and cloud": (
        "git",
        "github",
        "action",
        "actions",
        "java",
        "projects",
        "zed",
        "cloudflare",
        "runpod",
        "amd-dev-cloud",
        "benchmark",
        "format",
    ),
    "AI and models": (
        "llm",
        "openrouter",
        "copilot",
        "hermes",
        "hf",
        "monitor",
        "inference",
        "sglang",
        "torch",
        "vision-model",
        "qwen",
        "read",
    ),
    "Notes and documents": (
        "note",
        "latest",
        "md",
        "marp",
        "pdf",
        "card",
    ),
    "Images, audio, and video": (
        "image",
        "screenshot",
        "screenshot-linux",
        "gif",
        "gen-image",
        "gen-video",
        "ffmpeg",
        "whisper",
        "gcp-speech",
        "transcript",
        "conversation",
    ),
    "Search, news, and everyday tools": (
        "search",
        "news",
        "hackernews",
        "maps",
        "weather",
        "rain",
        "degree",
        "cook",
        "math",
        "x",
    ),
    "CLI configuration and utilities": (
        "help",
        "completion",
        "db",
        "env",
        "utils",
    ),
}


def print_command_index():
    print("Usage: ww <group> [command] [options]")
    print()
    print("Run ww system for local, Linux, macOS, Windows, and shared tools.")
    print("Run ww help --all for detailed usage across command groups.")
    print()
    for title, names in COMMAND_GROUPS.items():
        print(title)
        print(f"  {', '.join(names)}")


def print_full_help():
    from ww.system_commands import print_system_overview

    print("Usage: ww <group> [command] [options]")
    print("")
    print("Help:")
    print("  ww help <file_path>       LLM-powered help for a specific module file")
    print("  ww --help                 Browse command groups by task")
    print("  ww help [--all]           Show detailed command usage")
    print("")
    print("System tools:")
    print_system_overview()
    print("")
    print("Action:")
    print(
        "  ww action [workflow.yml]  Trigger a GitHub Actions workflow (default: gh-pages.yml)"
    )
    print("")
    print("Actions:")
    print(
        "  ww actions check          Check recent workflow runs (default: gh-pages.yml)"
    )
    print("  ww actions check --repo R --count N  Specify repo and count")
    print("")
    print("AMD Dev Cloud:")
    print(
        "  ww amd-dev-cloud snapshots    List snapshots (requires AMD_DEV_CLOUD_API_KEY)"
    )
    print(
        "  ww amd-dev-cloud start-train  Create GPU droplet from snapshot for training"
    )
    print("  ww amd-dev-cloud end-train    Snapshot and destroy a GPU droplet")
    print("  ww amd-dev-cloud delete-snapshot  Delete a snapshot")
    print("")
    print("Appearance:")
    print(
        "  ww appearance             Manage display appearance (dark/light/auto/show)"
    )
    print("")
    print("Benchmark:")
    print("  ww benchmark                  Run GPU benchmark locally")
    print("  ww benchmark --ssh HOST:PORT  Upload script and run on remote server")
    print("  ww benchmark --key PATH       SSH key (default: ~/.ssh/id_ed25519)")
    print("")
    print("Card:")
    print(
        "  ww card [--photo FILE] [--resume FILE] [-o DIR] [--lang en|zh] [--theme dark|light]"
    )
    print("                         [--scale N] [--qr FILE] [--llm]")
    print("                         Business card from resume + photo (avatar + card)")
    print("  ww card avatar [--photo FILE] [-o DIR]   Extract square face avatar only")
    print("")
    print("Clash:")
    print("  ww clash query-dns [host]   Test AliDNS DoH resolution")
    print("  ww clash gnome-proxy <set|unset>   Toggle GNOME proxy (Linux)")
    print("  ww clash macos-proxy <set|unset>   Toggle macOS proxy (networksetup)")
    print("  ww clash run                Full clash management with iterations")
    print("  ww clash select-provider    Select best proxy provider")
    print("  ww clash speed              Run speed test and select best proxy")
    print("  ww clash speed-tiktok       Run speedtest + TikTok load time")
    print("  ww clash top-proxies        Print top 5 fastest proxies (single-URL)")
    print("  ww clash top-proxies-multi  Print top 10 fastest proxies (multi-URL)")
    print("  ww clash wifi <on|off>      Toggle macOS Wi-Fi")
    print("")
    print("Cloudflare:")
    print("  ww cloudflare datasets       List Web Analytics datasets")
    print(
        "  ww cloudflare monthly-visit  Monthly page views & visits from Web Analytics"
    )
    print("  ww cloudflare pdf <file>     Parse Cloudflare Analytics PDF export")
    print("  ww cloudflare schema         Inspect GraphQL Account schema")
    print("  ww cloudflare zones          List Cloudflare zones")
    print("")
    print("Completion:")
    print("  ww completion install     Install zsh tab completion")
    print("  ww completion script      Print completion script")
    print("")
    print("Cook:")
    print(
        "  ww cook <minutes>        Set a cooking timer (notifies every 2min after expiry)"
    )
    print("  ww cook clear            Clear the cooking timer and stop notifications")
    print("")
    print("Copilot:")
    print("  ww copilot auth           Authenticate via GitHub OAuth device flow")
    print("  ww copilot chat           Chat with a Copilot model")
    print("  ww copilot models         List available Copilot models")
    print("")
    print("Conversation:")
    print("  ww conversation json <n>  Capture conversation JSON from stdin/clipboard")
    print(
        "  ww conversation generate <file>  Generate audio from conversation JSON (GCloud TTS)"
    )
    print(
        "  ww conversation notes     Convert conversation JSON files to markdown notes"
    )
    print(
        "  ww conversation to-video <file>  Create video from audio file with cover image"
    )
    print("  ww conversation to-image <file>  Resize and crop image to 854x480")
    print("")
    print("DB (Command History):")
    print("  ww db errors              Show recent error commands (--limit N)")
    print("  ww db recent              Show recent commands (--limit N)")
    print("  ww db search <pattern>    Search command history")
    print("  ww db stats               Show overall usage statistics")
    print("  ww db top                 Show most frequently used commands (--limit N)")
    print("")
    print("Degree (GDUFS Self-Study Exam):")
    print("  ww degree --pages N       Fetch N list pages (1-11, default 1)")
    print(
        "  ww degree --months N      Only articles from last N months (default 3, 0=all)"
    )
    print("  ww degree                 AI-categorize recent self-study notices")
    print("  ww degree list            Raw scraped list (no AI)")
    print("  ww degree practical       Filter notices about practical exams / scores")
    print("")
    print("Display:")
    print("  ww display <dark|light|auto|show>")
    print(
        "                        Switch macOS appearance (dark/light/auto) or show current"
    )
    print("")
    print("Env:")
    print(
        "  ww env update             Pick a top Arena model and update MODEL= in .env"
    )
    print("")
    print("Keyboard:")
    print(
        "  ww keyboard capslock-ctrl Toggle Caps Lock <-> Left Ctrl swap (Ubuntu/GNOME)"
    )
    print(
        "  ww env warp               Install Warp (the Agentic Dev Environment) on Linux"
    )
    print("  ww env ghostty           Install Ghostty terminal on Linux")
    print("  ww env github-desktop    Install GitHub Desktop on macOS and Linux")
    print("  ww env zed               Install Zed editor on macOS and Linux")
    print("")
    print("FFmpeg:")
    print("  ww ffmpeg m4a <file1.m4a> [file2.m4a ...]")
    print("                           Convert .m4a file(s) to MP3, combining into one")
    print("  ww ffmpeg merge <file1> <file2> [... <fileN>]")
    print("                           Merge two or more audio/video files into one")
    print("")
    print("Format:")
    print("  ww format <file.json>     Pretty-print a JSON file in-place")
    print("")
    print("GCP Speech:")
    print("  ww gcp-speech transcribe <file> [--lang LANG]")
    print("                           Transcribe audio via Google Cloud Speech-to-Text")
    print("  ww gcp-speech result <job-id> [--wait]")
    print("                           Query the result of a previous transcription job")
    print("")
    print("Gen-image:")
    print("  ww gen-image              Generate image from clipboard text (Imagen 3)")
    print("")
    print("Gen-video:")
    print(
        "  ww gen-video <file>       Generate a 15s short-form video (9:16) from a markdown note"
    )
    print(
        "                           5 slides × 3s, centered images, top/bottom text, no audio"
    )
    print("  ww gen-video <file>       With --upload: generate + upload to YouTube")
    print(
        "  ww gen-video upload       Upload a video to YouTube via YouTube Data API v3"
    )
    print("  ww gen-video set-privacy  Change privacy of an uploaded YouTube video")
    print("  ww gen-video server       Start the gen-video API server (FastAPI)")
    print(
        "  ww gen-video generate    Read pasteboard content and send to gen-video server"
    )
    print("  ww gen-video query <id>  Query the status of a video generation job")
    print("")
    print("GIF:")
    print("  ww gif                    Create GIF from images")
    print("")
    print("Git:")
    print("  ww git amend-push         Amend last commit and force push")
    print("  ww git check-filenames    Check git filenames")
    print("  ww git classify           Classify git commits")
    print("  ww git delete-commit      Delete a git commit")
    print("  ww git diff-tree          Show git diff tree")
    print("  ww git find-commit        Find a git commit")
    print("  ww git force-push         Force push to remote")
    print("  ww git gca                AI commit, no push (gemini-flash)")
    print("  ww git gpa                AI commit with pull+push (gemini-flash)")
    print("  ww git show               Show git commit details")
    print("  ww git squash             Squash git commits")
    print("")
    print("GitHub:")
    print("  ww github followers       List followers")
    print("  ww github following       List following")
    print("  ww github gitmessageai    Generate AI commit message and commit")
    print("  ww github info            Account info, plan, rate limits")
    print("  ww github interests <u1> <u2>  Compare GitHub interests between two users")
    print("  ww github notifications   List unread notifications")
    print("  ww github profile <user>  Detailed profile report for any GitHub user")
    print("  ww github rate            Show rate limit details")
    print("  ww github repos           List your repos (recently pushed)")
    print("  ww github starred         List starred repos")
    print("")
    print("Ghostty:")
    print("  ww ghostty                Open a Ghostty window at a random position")
    print("  ww ghostty close          Close all Ghostty windows")
    print("  ww ghostty focus <N>      Focus a Ghostty window by index or title")
    print("  ww ghostty list           List all open Ghostty windows")
    print("")
    print("HackerNews:")
    print(
        "  ww hackernews [--count N] [topic]  AI-agent reads HN (LangGraph, default 10)"
    )
    print("")
    print("Headphone:")
    print(
        "  ww headphone              Test audio devices: play tone, record and playback"
    )
    print("  ww headphone list         List connected audio devices")
    print("")
    print("Hermes:")
    print("  ww hermes check            Check Hermes agent note plugin health")
    print("")
    print("Memory:")
    print(
        "  ww memory <host>          Remote memory chip diagnostics (SPD, usage, health)"
    )
    print("")
    print("Monitor:")
    print(
        "  ww monitor huggingface       Check top 10 trending HF models, alert on change"
    )
    print("  ww monitor huggingface --now  Force alert even if unchanged")
    print("")
    print("Host:")
    print("  ww host                   Show all hosts")
    print("  ww host dmit              DMIT server")
    print("  ww host local             Local machine")
    print("  ww host workstation       Workstation (RTX 4070)")
    print("")
    print("HuggingFace:")
    print("  ww hf [username]          Show HuggingFace profile (default: lzwjava)")
    print(
        "  ww hf news                Trending models, datasets, and spaces (--limit N, --json)"
    )
    print(
        "  ww hf pull [repo] [path]  Download a HF model repo to local dir (--revision branch)"
    )
    print(
        "  ww hf push [path]         Upload local dir to HF model repo (--repo id, --message)"
    )
    print("  ww hf top30               Top 30 most-followed HF users")
    print("")
    print("Image:")
    print("  ww image avatar           Process avatar image")
    print("  ww image compress         Compress images")
    print("  ww image crop             Crop an image")
    print("  ww image exif             Scan images for EXIF GPS location data")
    print("  ww image face             Face-aware crop to resume/visa/ID sizes")
    print("  ww image photo-compress   Compress photos")
    print("  ww image remove-bg        Remove image background")
    print("  ww image whatsapp         Download images from WhatsApp Web via Safari")
    print("")
    print("Java:")
    print("  ww java analyze-deps      Analyze Java dependencies")
    print("  ww java analyze-packages  Analyze Java packages")
    print("  ww java analyze-poms      Analyze Maven POM files")
    print("  ww java analyze-spring    Analyze Spring Boot project")
    print("  ww java clean-log         Clean Java log files")
    print("  ww java mvn               Maven project utilities")
    print("")
    print("Inference:")
    print("  ww inference test [--model M]  Detect SGLang vs vLLM backend for a model")
    print("                              (default: tencent/hy3-preview)")
    print("")
    print("SGLang:")
    print("  ww sglang test [--port P]   Test a local SGLang server with different")
    print("                              input lengths (TTFT, tok/s, response check)")
    print("                              (default: http://localhost:30010)")
    print("")
    print("Latest:")
    print(
        "  ww latest notes [N]        Show filename and title of latest N notes (default 10)"
    )
    print("")
    print("LLM:")
    print(
        "  ww llm compare            Compare 6 models on clipboard prompt, judge winner"
    )
    print("")
    print("Maps:")
    print("  ww maps directions <from> <to> [--mode M]       Route directions")
    print("  ww maps elevation <lat,lng>            Elevation for location")
    print("  ww maps geocode <address>              Address to lat/lng")
    print("  ww maps home [lat,lng]                 Distance/time to home")
    print("  ww maps ip <address>                   Geolocate an IP")
    print("  ww maps location --paste [origin]      Trip report from clipboard URL")
    print("  ww maps nearby <lat,lng> [radius] [type]        Nearby places")
    print("  ww maps office [lat,lng]               Distance/time to OneLink office")
    print("  ww maps place <place_id>               Place details")
    print("  ww maps reverse <lat,lng>              Lat/lng to address")
    print("  ww maps search <query> [--near L] [--radius M]  Places text search")
    print("  ww maps test                           Test all Google Maps APIs")
    print("  ww maps timezone <lat,lng>             Timezone for location")
    print("")
    print("Markdown:")
    print(
        "  ww md md2img              Convert markdown to JPG/PNG via HTML screenshot (Playwright)"
    )
    print("")
    print("Marp:")
    print(
        "  ww marp <file.md>         Watch a markdown file and regenerate PDF via marp"
    )
    print("")
    print("Math:")
    print("  ww math tanh              Tanh (Hyperbolic Tangent) reference")
    print("  ww math tanh --plot       Generate and open tanh figure")
    print("  ww math tanh --values     Tanh value table")
    print("  ww math tanh --all        Tanh comprehensive reference")
    print("  ww math tanh x1 x2 ...    Custom x values for the table")
    print("")
    print("Network:")
    print("  ww network discover           Discover devices on local network")
    print("  ww network get-wifi-list      Get list of WiFi networks")
    print("  ww network hack-wifi          WiFi password utilities")
    print("  ww network ip-scan            Scan IP addresses on network")
    print("  ww network network-plot       Plot network topology")
    print("  ww network port-scan          Scan open ports")
    print("  ww network save-wifi-list     Save WiFi network list")
    print(
        "  ww network speed              Internet speed test (ping, jitter, bandwidth)"
    )
    print("  ww network physical-speed     Estimate speed via EM Doppler shift")
    print("  ww network wifi-gen-password  Generate WiFi password")
    print("  ww network wifi-scan          Scan for WiFi networks")
    print("  ww network wifi-scan-best     Scan WiFi and recommend best signal")
    print("  ww network wifi-util          WiFi utility tools")
    print("")
    print("News:")
    print(
        "  ww news nytimes [--count N]  Summarize NYTimes Chinese articles (default: 10)"
    )
    print(
        "  ww news finance [query]      Search and summarize finance news (default: 10)"
    )
    print("")
    print("Note:")
    print("  ww note                   Quick: clipboard → queue (fast)")
    print("  ww note --sync            Full pipeline: create, fix, commit, push")
    print("  ww note --private         Save to private-notes dir, skip git push")
    print("  ww note --code            LLM-wrap code in clipboard, then queue")
    print("  ww note process           Drain queue: create notes, commit, push")
    print("  ww note status            Show queue status")
    print("  ww note clear             Clear done/failed entries from queue")
    print("  ww note watch             Auto-process queue when new notes arrive")
    print("  ww note log               Quick: clipboard → log queue (fast)")
    print("  ww note html              Quick: clipboard → Jekyll HTML note (visual)")
    print("  ww note obfuscate <file>  Obfuscate sensitive data in a file")
    print("")
    print("OpenRouter:")
    print("  ww openrouter activity    Past week spend, requests, tokens (--days N)")
    print("  ww openrouter credits     Show credits balance")
    print("  ww openrouter info        Account summary: credits, usage, key details")
    print("  ww openrouter models      List available models")
    print("")
    print("Pi:")
    print("  ww pi set-model <provider>/<model>  Set pi agent default model")
    print("  ww pi show-model          Show pi agent default model")
    print("")
    print("PDF:")
    print("  ww pdf code2pdf           Convert code files in a directory to PDF")
    print("  ww pdf markdown-pdf       Convert a markdown file to PDF")
    print("  ww pdf md2png             Convert markdown to PNG via HTML+PDF (Chrome)")
    print("  ww pdf pdf-pipeline       Batch convert markdown posts to PDFs")
    print("  ww pdf scale-pdf          Scale a PDF using pdfjam")
    print("  ww pdf test-latex         Test LaTeX/pandoc PDF generation")
    print("  ww pdf update-pdf         Convert markdown files changed in last commit")
    print("")
    print("Process:")
    print("  ww proc kill-jekyll       Kill Jekyll server")
    print("  ww proc kill-pattern      Kill processes matching a pattern")
    print("  ww proc kill-port         Kill process on a given port")
    print("  ww proc kill-proxy        Kill macOS proxy")
    print("")
    print("Projects:")
    print("  ww projects count         Count directories in ~/projects")
    print("")
    print("Proxy (network mode):")
    print("  ww proxy status           Show mode, proxy URL and whether it is up")
    print("  ww proxy auto             Use the proxy only when it is listening")
    print("  ww proxy on               Always use the proxy (mainland China)")
    print("  ww proxy off              Never use a proxy (e.g. Hong Kong)")
    print("  ww proxy port 7890        Set the proxy port")
    print("  ww proxy url HOST:PORT    Set the full proxy URL")
    print("  ww projects update [name|@cat...]  Update git repos (default: repos.json)")
    print("")
    print("Qwen (Vision):")
    print("  ww qwen vl [--image file] [prompt]  Query local Qwen2-VL vision model")
    print("")
    print("Read (RAG):")
    print("  ww read index <dir>       Index documents in a directory (BGE + FAISS)")
    print("  ww read query <question>  Ask a question over indexed documents")
    print("  ww read query <q> --top-k N  Use N retrieved chunks (default 5)")
    print("")
    print("RunPod:")
    print(
        "  ww runpod start <gpu> [name]  Create and start a pod (rtx4000ada, h200, a100, ...)"
    )
    print("  ww runpod list                List all pods")
    print("  ww runpod ssh <pod_id>        SSH into a pod")
    print("  ww runpod stop <pod_id>       Stop a pod")
    print("  ww runpod delete <pod_id>     Delete a pod")
    print("  ww runpod gpus                List available GPU types")
    print("  ww runpod send <file>         Send a file (one-time code)")
    print("  ww runpod receive <code>      Receive a file via code")
    print("  ww runpod user                Account info")
    print("  ww runpod billing             Billing history")
    print("  ww runpod raw <args...>       Pass raw args to runpodctl")
    print("")
    print("Screenshot:")
    print("  ww screenshot [DELAY]     Take a screenshot (macOS, --dir)")
    print(
        "  ww screenshot interact-note [--skip-analysis]  Interactively capture screenshots and create a note"
    )
    print(
        "  ww screenshot note [--skip-analysis]  Create a note from latest screenshot(s)"
    )
    print(
        "  ww screenshot-linux       Take a screenshot (Linux, --no-save to clipboard, --area 1-4 for quadrant)"
    )
    print("")
    print("Search:")
    print("  ww search                 Web search (multi-engine)")
    print("  ww search bing            Search with Bing")
    print("  ww search code            Search code")
    print("  ww search ddg             Search with DuckDuckGo")
    print("  ww search ecosia          Search with Ecosia")
    print("  ww search filename        Search by filename")
    print("  ww search startpage       Search with StartPage")
    print("  ww search tavily          Search with Tavily API")
    print("  ww search web --json      JSON output for LLM tool use")
    print("")
    print("Sync:")
    print("  ww sync bashrc [back|forth] Sync .bashrc file")
    print("  ww sync claude            Sync Claude Code settings")
    print(
        "  ww sync hermes [back|forth]  Sync config.yaml, SOUL.md, hooks/, plugins/, agent-hooks/ (forth: ~/.hermes/ -> $CONFIG_DIR)"
    )
    print("  ww sync ssh [back|forth]    Sync .ssh directory")
    print("  ww sync ww [back|forth]    Sync .env to/from $CONFIG_DIR/ww/")
    print("  ww sync zed [back|forth]   Sync ~/.config/zed/ directory (Zed config)")
    print("  ww sync zprofile [back|forth] Sync .zprofile file")
    print("")
    print("Torch:")
    print("  ww torch                  Find all Pythons and check which have PyTorch")
    print("")
    print("Utils:")
    print("  ww utils base64           Encode/decode base64")
    print("  ww utils ccr              CCR utility")
    print("  ww utils clean-zip        Clean zip files")
    print("  ww utils decode-jwt       Decode a JWT token")
    print("  ww utils py2txt           Convert Python files to text")
    print("  ww utils request-proxy    Make HTTP request via proxy")
    print("  ww utils smart-unzip      Smart unzip archives")
    print("  ww utils unzip            Unzip an archive")
    print("")
    print("Vision Model:")
    print(
        "  ww vision-model test [--model MODEL]  Test VISION_MODEL via OpenRouter (image + text)"
    )
    print("")
    print("Weather:")
    print("  ww rain                   Record video, analyze rain intensity (in-car)")
    print("  ww rain --seconds 5       Longer video capture")
    print("  ww weather                Today's weather (auto-detect location)")
    print("  ww weather N              Today + next N days (1-3)")
    print("  ww weather <city>         Weather for a city")
    print("  ww weather N <city>       N days for a city")
    print("  ww weather --detail       With network/location details")
    print("  ww weather --json         JSON output")
    print("  ww weather --oneline      One-line summary")
    print("")
    print("Whisper:")
    print("  ww whisper <file.mp4>     Transcribe via whisper (Chinese, large, CUDA)")
    print(
        "  ww whisper <file> --low-memory  Low-VRAM transcription (faster-whisper: fp16 ~3.2 GB / int8 ~1.1 GB for large-v3)"
    )
    print(
        "  ww whisper diarize <file> Transcribe with speaker labels (whisperx + pyannote)"
    )
    print(
        "  ww whisper organize <file.txt>  Lightly clean: fix grammar, remove noise, third-person narration"
    )
    print(
        "  ww whisper refine <file.txt>  Refine transcription to .md via OpenRouter (deepseek-v4-flash)"
    )
    print("")
    print("Transcript:")
    print(
        "  ww transcript <file.json>      Extract transcript from Google Cloud STT JSON to markdown"
    )
    print("  ww transcript <file.json> -o out.md  Write markdown to file")
    print("")
    print("X (Twitter):")
    print(
        "  ww x post --n 5           Generate X posts from markdown files in original/"
    )
    print("  ww x unfollow --count 500           Smart bulk unfollow via LLM")
    print("  ww x unfollow --count 500 --delay 3  Adjust delay between unfollows")
    print("")
    print("Zed:")
    print(
        "  ww zed [path]             Open Zed connected to remote workstation via SSH"
    )
