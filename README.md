<pre>
 _._     _,-'""`-._        paper
(,-.`._,'(       |\`-/|    
    `-.-' \ )-`( , o o)    мягкий бумажный сетап для windows + wsl
          `-    \`_`"'-    терминал · задачи · виджеты · одна палитра
</pre>

светлый фон, графитовый текст, приглушённые цвета, JetBrains Mono везде.
или тёмный [gruvbox](#темы) / VS Code Dark Modern — одной строкой в конфиге.
задачи живут в заметках дня Obsidian, а управляются из терминала.

<p align="center"><img src="docs/terminal.png" width="720" alt="терминал: сводка и t"></p>

---

## что внутри

| | |
|---|---|
| **`t`** | задачи и заметки Obsidian из терминала: статусы, учёт времени, лог дня, перенос, поиск |
| **сводка** | кот, дата, аптайм и задачи на сегодня — в каждой новой вкладке tmux и при открытии терминала |
| **tmux** | вкладки и панели на `Alt` без префикса, работает и в русской раскладке |
| **keys** | шпаргалка по всем клавишам — командой `keys` или `F1` прямо в tmux |
| **alacritty** | бумажная палитра, блочный курсор, `Ctrl+V` / `Ctrl+Shift+C`, кириллица в хоткеях |
| **mini** | промпт `dir $ ` для oh-my-zsh, без ничего лишнего |
| **nvim** | тема paper, тихая строка состояния, поиск, дерево, git, LSP для Python/Rust/C, стартовый экран с котом и задачами, `:T` для задач |
| **виджеты** | часы, календарь с задачами, VPN, графики cpu/mem/net, напоминания Windows за 15 минут |
| **obsidian · vs code** | сниппет и цвета в той же палитре (у vs code есть тёмная версия и gruvbox) |
| **темы** | `paper` (светлая), `gruvbox` или `vscode` (тёмные) — терминал, tmux, nvim, виджеты |
| **обои** | конвертер фото → ASCII ровно под разрешение монитора |

<p align="center"><img src="docs/widgets.png" width="560" alt="виджеты"></p>

## установка

**wsl / linux** — нужны `zsh`, `tmux`, `python3`:

```sh
git clone <этот репо> ~/paper && bash ~/paper/install.sh
$EDITOR ~/.config/paper/config      # путь к волту и папки заметок
t config && t help
```

**windows** — PowerShell, без прав администратора:

```powershell
.\install.ps1                                            # alacritty + шрифт
.\install.ps1 -Vault "$env:USERPROFILE\Documents\vault"  # + сниппет obsidian
.\install.ps1 -Widgets                                   # + виджеты в автозагрузку
```

оба установщика можно гонять повторно: свои файлы обновляют, чужие уносят в `*.bak-<дата>`,
твой конфиг и арт не трогают.

<pre>
("`-''-/").___..--''"`-._
 `6_ 6  )   `-.  (     ).`-.__.`)
 (_Y_.)'  ._   )  `._ `. ``-..-'
   _..`--'_..-_/  /--'_.'
  ((((.-''  ((((.'  (((.-'
</pre>

## t

```
t                     сегодня              t start форм  [/] пошёл таймер
t tom · t +3 · t week другие дни           t pause       пауза, время копится
t add 16:00 текст     со временем          t done        [x] готово · за 1ч 10м
t add @tom текст      на другой день       t now         что тикает прямо сейчас
t rollover            вчерашнее на сегодня t report      куда ушло время за день
t prio 2 · t at 2 -   приоритет · время    t mv 3 [день] [>] перенести
t find слово          поиск по волту       t help        всё остальное
t report week·month   время за период      t stats [month] закрыто, %, серия
```

заметки пишутся в ту же заметку дня: `t note текст` — в `## Notes`, `t log текст` — в `## Work log` с временем,
`t notes` показывает всё за день. заголовки разделов настраиваются в конфиге.

задачу можно указать номером, куском текста (`t start форм`) или не указывать вовсе — тогда выбор через fzf.
в работе всегда одна задача: старт новой ставит прошлую на паузу. таймер виден справа в строке tmux
и в сводке, а итог пишется прямо в заметку — `[spent:: 1h 10m] ✅ 2026-11-19`, это понимает Dataview.

статусы — как в плагине Obsidian Tasks, так что заметки остаются обычным markdown.
задача со временем (`t add 16:00 …`) даёт уведомление Windows за 15 минут, если запущены виджеты.

## nvim

конфиг в [`nvim/`](nvim), ставится тем же `install.sh`, плагины тянет lazy.nvim при первом запуске.
тема — своя [`colors/paper.lua`](nvim/colors/paper.lua) (есть тёмная: `:set background=dark`),
с `THEME="gruvbox"` — [gruvbox.nvim](https://github.com/ellisonleao/gruvbox.nvim).
только для nvim можно `NVIM_COLORS="vscode"` — VS Code Dark Modern ([vscode.nvim](https://github.com/Mofiqul/vscode.nvim)) или `NVIM_COLORS="concoctis"` — порт VS Code-темы gruvboxConcoctis dark hard ([`colors/concoctis.lua`](nvim/colors/concoctis.lua)).

```
пробел — лидер            Ctrl+P  файлы      Ctrl+F  поиск по тексту     пробел e  дерево
автодополнение всплывает само, Tab — выбор, Enter — принять          K  документация
gd  к определению   gr  ссылки   пробел rn  переименовать   пробел ca  действия
пробел tt  задачи   пробел ta  добавить   пробел ts  начать   пробел td  готово
пробел tn  заметка  пробел tl  лог        :T любая команда t             пробел  — подсказки клавиш
```

## настройка

всё в `~/.config/paper/config` (пример — [`config.example`](config.example)):

```sh
THEME="paper"                              # или gruvbox
VAULT="/mnt/c/Users/YOU/Documents/vault"   # волт, как его видно из wsl
DAILY_DIR="daily"                          # папка заметок дня
DAILY_TEMPLATE="templates/daily.md"        # шаблон для новых заметок
ART="$HOME/.config/paper/art.txt"          # любой текстовый арт для сводки
GREET_TASKS=3                              # сколько задач показывать
POPUP=1                                    # сводка при открытии терминала
```

в [`art/`](art) лежат ещё варианты (кот, пума, длинный кот, терминал) — просто скопируй любой в `~/.config/paper/art.txt`.

виджеты читают `widgets.config.json` рядом с собой: волт, клиенты VPN, за сколько минут напоминать
([пример](windows/widgets/widgets.config.example.json)).

## темы

три палитры: **paper** — светлая бумага, **gruvbox** — тёплая тёмная ([gruvbox](https://github.com/morhetz/gruvbox), medium),
**vscode** — VS Code Dark Modern: фон редактора #1f1f1f, цвета терминала из подсветки редактора, nvim — [vscode.nvim](https://github.com/Mofiqul/vscode.nvim).

<p align="center"><img src="docs/terminal-gruvbox.png" width="560" alt="терминал в gruvbox">
<img src="docs/widgets-gruvbox.png" width="400" alt="виджеты в gruvbox"></p>

```sh
# wsl: tmux, nvim, сводка
sed -i 's/^THEME=.*/THEME="gruvbox"/' ~/.config/paper/config && bash ~/paper/install.sh
```

```powershell
# windows: alacritty и виджеты
.\install.ps1 -Theme gruvbox -Widgets
```

| | paper | gruvbox | vscode |
|---|---|---|---|
| alacritty | [`themes/paper.toml`](alacritty/themes/paper.toml) | [`themes/gruvbox.toml`](alacritty/themes/gruvbox.toml) | [`themes/vscode.toml`](alacritty/themes/vscode.toml) |
| tmux | [`themes/paper.conf`](tmux/themes/paper.conf) | [`themes/gruvbox.conf`](tmux/themes/gruvbox.conf) | [`themes/vscode.conf`](tmux/themes/vscode.conf) |
| nvim | `colors/paper.lua` | gruvbox.nvim | vscode.nvim |
| виджеты | `"theme": "paper"` | `"theme": "gruvbox"` (+ `"font": "Inter"`, если положить шрифт в `fonts\`) | `"theme": "vscode"` |
| vs code | [`paper-*.jsonc`](vscode) | [`gruvbox.jsonc`](vscode/gruvbox.jsonc) + `jdinhlife.gruvbox` | встроенная Dark Modern |
| obsidian | сниппет | тема «Obsidian gruvbox» + тот же сниппет | тёмная тема по умолчанию + сниппет |
| обои | `ascii_photo.py` | он же, потом `tools/ascii_tint.py` | `ascii_tint.py … 0 vscode` |

## палитра

<p align="center"><img src="docs/palette.png" width="720" alt="палитра"></p>

одна палитра на всё: alacritty, tmux, zsh, fzf, виджеты, obsidian, vs code.

## обои

```sh
python tools/ascii_photo.py фото.jpg обои.png 1920 1080 13 JetBrainsMono-Bold.ttf [ширина_полосы_слева]
```

тёмные версии: `python tools/ascii_tint.py обои.png обои-тёмные.png [полоса_слева] [gruvbox|vscode]`.

рендерь ровно в разрешение монитора — тогда символы чёткие. тёмные места заливаются фактурой
из `@ # % & $`, тонкие линии — штрихами `/ \ | -`.

## удалить

`~/.local/bin/{t,term-start}`, `~/.config/{paper,zsh/greet.zsh}`, блок `>>> paper >>>` в `~/.zshrc`,
`~/.tmux.conf` — а рядом лежат `*.bak-*`, если хочешь вернуть как было.

<pre>
           __..--''``---....___   _..._    __
 /// //_.-'    .-/";  `        ``&lt;._  ``.''_ `. / // /
///_.-' _..--.'_    \                    `( ) ) // //
/ (_..-' // (&lt; _     ;_..__               ; `' / ///
 / // // //  `-._,_)' // / ``--...____..-' /// / //
</pre>

<sub>MIT · сделано для себя, валяется для всех · ASCII-арт котов — <a href="https://www.asciiart.eu/animals/cats">asciiart.eu</a>, художники неизвестны (см. <a href="art/CREDITS.md">art/CREDITS.md</a>)</sub>
