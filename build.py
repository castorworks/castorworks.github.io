#!/usr/bin/env python3
"""Writes the site's pages. Run it after changing the text below; the HTML it writes is what gets served."""
from pathlib import Path
from urllib.parse import quote

EMAIL = "riclavaz@gmail.com"
COPYRIGHT = "© 2026 Chongqing Hyperits Network Technology Co., Ltd."

PAGE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="{icon_url}">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<main>
<header>
<img src="{icon_url}" alt="">
<div><h1>{app_name}</h1><p>{tagline}</p></div>
</header>
<nav>
<a href="{support_url}"{support_current}>{support_label}</a>
<a href="{privacy_url}"{privacy_current}>{privacy_label}</a>
{deletion_link}<span class="spacer"></span>
<a href="{other_url}" lang="{other_lang}">{other_label}</a>
</nav>
{body}
<footer>{copyright}</footer>
</main>
</body>
</html>
"""

TEXT = {
    "en": dict(
        app_name="ScreenshotEasy", lang="en", tagline="Capture, annotate, pin, and recognize text on your Mac",
        support_label="Support", privacy_label="Privacy Policy", other_label="简体中文", other_lang="zh-Hans",
        support_title="ScreenshotEasy Support", support_description="Help and contact for ScreenshotEasy, a screenshot tool for macOS.",
        privacy_title="ScreenshotEasy Privacy Policy", privacy_description="ScreenshotEasy does not collect, transmit, or share any data.",
        support=f"""<h2>Getting started</h2>
<p>ScreenshotEasy lives in the menu bar and has no Dock icon. Click its icon in the menu bar, or press <kbd>⌃⌘A</kbd> to capture a region and <kbd>⌃⇧3</kbd> to capture the full screen.</p>

<h2>Common questions</h2>
<h3>Nothing happens when I capture, or the capture is blank</h3>
<p>macOS needs your permission before an app can read the screen. Open System Settings → Privacy &amp; Security → Screen &amp; System Audio Recording, turn on ScreenshotEasy, then quit and reopen the app.</p>
<h3>A shortcut doesn’t work</h3>
<p>Another app may be using the same keys. Open Settings from the menu bar icon and record a different shortcut, or clear the one that conflicts.</p>
<h3>Where do my screenshots go?</h3>
<p>To the clipboard. A file is written only when you choose Save, by default into <code>~/Pictures/ScreenshotEasy</code>. You can pick another folder and switch between PNG and JPEG in Settings.</p>
<h3>How do I capture a menu or a tooltip that disappears?</h3>
<p>Use Capture After Delay in the menu bar menu. You get 3 or 5 seconds to open the menu before the screen is captured.</p>
<h3>How do I close or move a pinned screenshot?</h3>
<p>Drag it to move it and scroll over it to zoom. Double-click it, or press <kbd>Esc</kbd> while the pointer is over it, to close it. Right-click it for opacity and actual size.</p>
<h3>Which languages does text recognition support?</h3>
<p>Chinese (Simplified and Traditional) and English. Recognition runs on your Mac.</p>
<h3>How do I turn off the list of recent screenshots?</h3>
<p>Turn off “Keep recent screenshots” in Settings. The captures already kept are deleted at the same time.</p>
<h3>How do I change the app’s language?</h3>
<p>Choose one under Language in Settings. It takes effect right away.</p>

<div class="contact">
<h2>Contact</h2>
<p>If something isn’t working or you have a suggestion, write to <a href="mailto:{EMAIL}">{EMAIL}</a>. Including your macOS version and what you were doing helps a lot.</p>
</div>""",
        privacy=f"""<h2>Privacy Policy</h2>
<p>Last updated: October 9, 2026</p>
<p>ScreenshotEasy does not collect, transmit, or share any data.</p>
<ul>
<li><strong>No network access.</strong> The app never connects to the internet. It has no account system, no analytics, no advertising, and no third-party tracking.</li>
<li><strong>Screen content.</strong> The app reads your screen only when you start a capture. This requires the Screen Recording permission, which you grant in System Settings and can revoke at any time.</li>
<li><strong>Where captures go.</strong> A capture is placed on the clipboard. It is written to a file only when you choose Save, in the folder you selected.</li>
<li><strong>History.</strong> If “Keep recent screenshots” is on, your last 20 captures are stored inside the app’s own sandbox container on your Mac. Turning the setting off deletes them.</li>
<li><strong>Text recognition.</strong> Text is recognized on your Mac with Apple’s Vision framework. Nothing is uploaded.</li>
</ul>
<p>Deleting the app and its container removes everything it has stored.</p>

<div class="contact">
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>""",
    ),
    "zh": dict(
        app_name="ScreenshotEasy", lang="zh-Hans", tagline="Mac 上的截图、标注、钉图与文字识别工具",
        support_label="技术支持", privacy_label="隐私政策", other_label="English", other_lang="en",
        support_title="ScreenshotEasy 技术支持", support_description="macOS 截图工具 ScreenshotEasy 的使用帮助与联系方式。",
        privacy_title="ScreenshotEasy 隐私政策", privacy_description="ScreenshotEasy 不收集、不传输、不共享任何数据。",
        support=f"""<h2>开始使用</h2>
<p>ScreenshotEasy 常驻菜单栏，没有 Dock 图标。点击菜单栏上的图标，或按 <kbd>⌃⌘A</kbd> 区域截图、<kbd>⌃⇧3</kbd> 全屏截图。</p>

<h2>常见问题</h2>
<h3>截图没有反应，或者截出来是空白</h3>
<p>应用读取屏幕内容之前需要你的授权。打开“系统设置 → 隐私与安全性 → 录屏与系统录音”，打开 ScreenshotEasy 的开关，然后退出并重新打开应用。</p>
<h3>快捷键不起作用</h3>
<p>可能有其他应用占用了同样的按键。从菜单栏图标打开“设置”，重新录制一个快捷键，或者清除冲突的那个。</p>
<h3>截图保存到哪里了？</h3>
<p>截图默认只进剪贴板。只有在你选择“保存”时才会写入文件，默认位置是 <code>~/Pictures/ScreenshotEasy</code>。保存位置和格式（PNG 或 JPEG）可以在设置里更改。</p>
<h3>怎么截取一动鼠标就消失的菜单或提示？</h3>
<p>使用菜单栏菜单里的“延时截图”。你有 3 秒或 5 秒的时间先把菜单打开，然后才会截屏。</p>
<h3>钉在屏幕上的截图怎么移动和关闭？</h3>
<p>拖动可以移动，滚轮可以缩放。双击，或者鼠标悬停在上面时按 <kbd>Esc</kbd>，可以关闭。右键菜单里可以调整不透明度、恢复实际大小。</p>
<h3>文字识别支持哪些语言？</h3>
<p>中文（简体和繁体）和英文。识别全程在本机完成。</p>
<h3>怎么关闭“最近的截图”？</h3>
<p>在设置里关闭“保留最近的截图”。已经保留的截图会同时被删除。</p>
<h3>怎么更改应用的语言？</h3>
<p>在设置的“语言”里选择，立即生效。</p>

<div class="contact">
<h2>联系我们</h2>
<p>遇到问题或者有建议，请发邮件到 <a href="mailto:{EMAIL}">{EMAIL}</a>。附上 macOS 版本和当时的操作，会更容易定位问题。</p>
</div>""",
        privacy=f"""<h2>隐私政策</h2>
<p>最后更新：2026 年 10 月 9 日</p>
<p>ScreenshotEasy 不收集、不传输、不共享任何数据。</p>
<ul>
<li><strong>不联网。</strong>应用从不连接互联网，没有账号系统，没有数据统计，没有广告，也没有第三方追踪。</li>
<li><strong>屏幕内容。</strong>只有在你发起截图时，应用才会读取屏幕内容。这需要屏幕录制权限，由你在系统设置中授予，并可随时撤销。</li>
<li><strong>截图去向。</strong>截图会放入剪贴板。只有在你选择保存时，才会写入你指定的文件夹。</li>
<li><strong>历史记录。</strong>开启“保留最近的截图”时，最近 20 张截图保存在本机的应用沙盒容器内。关闭该设置会将其删除。</li>
<li><strong>文字识别。</strong>文字识别通过 Apple 的 Vision 框架在本机完成，不会上传任何内容。</li>
</ul>
<p>删除应用及其容器即可清除它保存的全部内容。</p>

<div class="contact">
<h2>联系方式</h2>
<p>对本政策有疑问，请联系 <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>""",
    ),
}

ROOTS = {"en": "/screenshoteasy/", "zh": "/screenshoteasy/zh/"}

HYPERITS_SECURITY_TEXT = {
    "en": dict(
        app_name="Hyperits Security", lang="en", tagline="Vulnerability alerts for the components you follow",
        support_label="Support", privacy_label="Privacy Policy", other_label="简体中文", other_lang="zh-Hans",
        support_title="Hyperits Security Support",
        support_description="Help with Hyperits Security accounts, component subscriptions, and notifications.",
        privacy_title="Hyperits Security Privacy Policy",
        privacy_description="How Hyperits Security handles account, subscription, and device information.",
        deletion_label="Delete Account",
        deletion_title="Hyperits Security Account and Data Deletion",
        deletion_description="Request deletion of your Hyperits Security account or selected app data by email, even after uninstalling the app.",
        support=f"""<h2>Getting started</h2>
<p>Use <strong>Radar</strong> to browse public vulnerability notices. Sign in to save your subscriptions and sync your inbox across the app, WeChat Mini Program, and <a href="https://cve.holdon.work/">web portal</a>.</p>

<h2>Common questions</h2>
<h3>How do I sign in?</h3>
<p>On iPhone or iPad, use Sign in with Apple or an app login code from the WeChat Mini Program. On Android, use the Mini Program login code. If you already use the Mini Program and want to use Apple sign-in for the same account, choose the option to link your existing account when you sign in.</p>

<h3>How do I follow a component?</h3>
<p>Open <strong>Subscriptions</strong> and add a component. If several entries share a name, choose the vendor you use. Enter a version to check that release or leave it blank to follow all versions.</p>

<h3>Where do alerts appear?</h3>
<p>Matched vulnerability notifications appear in the app’s inbox. To receive device alerts, enable native push in the app’s settings and allow notifications in the device’s settings.</p>

<h3>How do I delete my account?</h3>
<p>While signed in on iPhone or iPad, open <strong>Settings → Delete Account</strong>. If asked to sign in again, use the same account, then return to Settings and confirm the deletion. This permanently removes your shared account, subscriptions, inbox, and linked devices and ends your sign-in sessions across the apps, Mini Program, and web portal.</p>
<p>You can also <a href="/hyperits-security/account-deletion/">request account and data deletion without using the app</a>.</p>

<div class="contact">
<h2>Contact support</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>. For troubleshooting, include your platform, app version, and the steps to reproduce the issue. Leave passwords, login codes, and account tokens out of your message.</p>
</div>""",
        privacy=f"""<h2>Privacy Policy</h2>
<p>Last updated: December 9, 2026</p>
<p>Chongqing Hyperits Network Technology Co., Ltd. operates Hyperits Security, a service for following software vulnerabilities. This policy covers the iOS and Android apps, the WeChat Mini Program, and the web portal.</p>

<h2>Information we process and why</h2>
<ul>
<li><strong>Account and sign-in information.</strong> We use a WeChat account identifier or a hashed Apple account identifier to recognize your account. When you link sign-in methods, we associate them with the same account. We use temporary login codes and session credentials to authenticate you. If you set an account nickname, we save it for display.</li>
<li><strong>Subscriptions and settings.</strong> We save the components, vendors, versions, and labels you choose, along with your language and notification preferences. We use these settings to match public vulnerability records and sync your subscriptions, inbox, and read status across signed-in devices.</li>
<li><strong>Push notification information.</strong> If you enable native push, we use an app installation identifier and the device push token to send notifications to that installation.</li>
<li><strong>Service operations and support.</strong> The service records request and error information to run and troubleshoot the application. If you contact support, we use your email address and the information you provide to respond.</li>
</ul>
<p>You can browse public vulnerability information without signing in on the mobile apps and web portal. The apps store preferences such as your selected language on your device. When you sign in, the app keeps a session credential so you can stay signed in.</p>

<h2>Sign-in and push providers</h2>
<p>WeChat and Apple help verify sign-ins, according to the method you choose. If you turn on device notifications, Apple Push Notification service on iOS or Google Firebase Cloud Messaging on Android processes the destination token and notification content to deliver those alerts.</p>

<h2>Managing your information</h2>
<p>You can remove subscriptions and individual inbox items in the app. You can turn off push in the app or change notification permissions in your device settings. We keep account and subscription information to provide the service and respond to support requests.</p>

<h2>Deleting your account</h2>
<p>In the iPhone or iPad app, open <strong>Settings → Delete Account</strong>. If you are asked to sign in again, use the same account before confirming deletion. We delete the shared account and its subscriptions, inbox, and device registrations, and end its sign-in sessions. This applies across the apps, Mini Program, and web portal. Support correspondence is kept separately from the account. After deletion, if you used Sign in with Apple, follow <a href="https://support.apple.com/en-ie/102571">Apple’s instructions to stop using Sign in with Apple</a> for Hyperits Security.</p>
<p>You can <a href="/hyperits-security/account-deletion/">request account and data deletion by email</a> even if you no longer have the app.</p>

<div class="contact">
<h2>Privacy contact</h2>
<p>For questions about this policy or requests about your account data, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>""",
        deletion=f"""<h2>Delete your Hyperits Security account or data</h2>
<p>You can email us to delete your shared account and its data, or to delete specific app data while keeping your account. You can send either request after uninstalling the app.</p>

<div class="contact">
<h2>Request deletion by email</h2>
<ul>
<li><a href="mailto:{EMAIL}?subject={quote('Hyperits Security account deletion')}">Email a request to delete my account and data</a></li>
<li><a href="mailto:{EMAIL}?subject={quote('Hyperits Security selected data deletion')}">Email a request to delete specific data and keep my account</a></li>
</ul>
<p>Both requests go to {EMAIL}.</p>
<ol>
<li>Say whether you want to delete the whole account or specific data. For specific data, describe which component subscriptions, inbox messages, or notification device registrations you want removed.</li>
<li>Tell us which platform and sign-in method (WeChat or Apple) you used. Include your nickname if you remember it, and let us know if you can no longer sign in.</li>
<li>Support will reply to verify that you control the account and confirm what to delete. Leave passwords, one-time login codes, and account or push tokens out of your email.</li>
<li>Support will confirm when your request is complete.</li>
</ol>
</div>

<h2>What gets deleted</h2>
<p><strong>Whole account.</strong> We permanently remove your account and its linked sign-in identifiers, component subscriptions and preferences, inbox and read history, device registrations, and sign-in sessions.</p>
<p><strong>Specific data.</strong> We remove the data you identify in your request. Your shared account remains active.</p>
<p>Deletion applies to the shared data across the Android and iOS apps, WeChat Mini Program, and web portal.</p>
<p>Support correspondence is stored separately from your account. The <a href="/hyperits-security/privacy/">Privacy Policy</a> explains how we use this correspondence.</p>""",
    ),
    "zh": dict(
        app_name="海狸安管", lang="zh-Hans", tagline="关注你使用的组件，接收匹配的漏洞提醒",
        support_label="技术支持", privacy_label="隐私政策", other_label="English", other_lang="en",
        support_title="海狸安管技术支持", support_description="海狸安管账号、组件订阅与通知的使用帮助。",
        privacy_title="海狸安管隐私政策", privacy_description="了解海狸安管如何处理账号、订阅与设备信息。",
        deletion_label="删除账号",
        deletion_title="删除海狸安管账号或数据",
        deletion_description="通过电子邮件申请删除海狸安管账号或指定的应用数据，已卸载应用也可以发起申请。",
        support=f"""<h2>开始使用</h2>
<p>在<strong>雷达</strong>浏览公开漏洞。登录后可保存订阅，并在客户端、微信小程序和<a href="https://cve.holdon.work/">网页门户</a>同步收件箱。</p>

<h2>常见问题</h2>
<h3>怎么登录？</h3>
<p>iPhone 和 iPad 支持使用 Apple 登录或微信小程序的 App 登录码。Android 使用小程序登录码。如果你已经使用小程序，想用 Apple 登录同一个账号，请在登录时选择关联已有账号。</p>

<h3>怎么关注组件？</h3>
<p>打开<strong>订阅</strong>并添加组件。如果有同名条目，请选择你使用的厂商。填入版本可以关注该版本的漏洞，留空则关注该组件的全部版本。</p>

<h3>在哪里查看提醒？</h3>
<p>匹配的漏洞会显示在应用的收件箱中。如需接收设备提醒，请在应用设置中开启本机推送，并在系统设置中授权通知。</p>

<h3>怎么删除账号？</h3>
<p>在 iPhone 或 iPad 登录后，进入<strong>设置 → 删除账号</strong>。如果系统要求重新登录，请登录同一个账号，回到设置并确认删除。删除会永久移除客户端、小程序和网页门户共用的账号、订阅、收件箱与设备绑定，并结束该账号的登录会话。</p>
<p>你也可以<a href="/hyperits-security/zh/account-deletion/">在应用之外申请删除账号及相关数据</a>。</p>

<div class="contact">
<h2>联系我们</h2>
<p>请发邮件到 <a href="mailto:{EMAIL}">{EMAIL}</a>。遇到问题时可附上使用的平台、应用版本和复现步骤。邮件里请勿发送密码、登录码或账号令牌。</p>
</div>""",
        privacy=f"""<h2>隐私政策</h2>
<p>最后更新：2026 年 12 月 9 日</p>
<p>海狸安管是用于关注软件漏洞的服务，由 Chongqing Hyperits Network Technology Co., Ltd. 运营。本政策适用于 iOS 和 Android 客户端、微信小程序和网页门户。</p>

<h2>处理的信息及用途</h2>
<ul>
<li><strong>账号和登录信息。</strong>我们使用微信账号标识或经过哈希处理的 Apple 账号标识来识别你的账号。你关联登录方式时，我们会将不同的登录方式关联到同一个账号。一次性登录码和会话凭据用于验证登录。如果你设置了昵称，我们会保存它用于显示。</li>
<li><strong>订阅和设置。</strong>我们保存你选择的组件、厂商、版本、备注、语言和通知偏好，用于匹配公开漏洞，并在已登录的设备间同步订阅、收件箱和已读状态。</li>
<li><strong>推送通知信息。</strong>如果你开启本机推送，我们使用应用安装标识和设备推送令牌，将提醒发送到对应设备。</li>
<li><strong>服务运行和技术支持。</strong>服务会记录请求与错误信息，用于运行和排查问题。你联系我们时，我们使用你的邮件地址和你主动提供的信息回复请求。</li>
</ul>
<p>你可以在移动客户端或网页门户免登录浏览公开漏洞信息。应用在设备上保存语言等设置。登录后，应用会保存会话凭据以维持登录状态。</p>

<h2>登录和推送服务</h2>
<p>微信和 Apple 会根据你选择的方式协助验证登录。如果你开启设备通知，iOS 使用 Apple 推送通知服务，Android 使用 Google Firebase Cloud Messaging。相应服务会处理目标设备的推送令牌和送达通知所需的内容。</p>

<h2>管理你的信息</h2>
<p>你可以在应用中移除订阅或单条收件箱消息，也可以关闭本机推送或在系统设置中更改通知权限。我们保留提供服务和处理支持请求所需的账号及订阅信息。</p>

<h2>删除账号</h2>
<p>在 iPhone 或 iPad 客户端，进入<strong>设置 → 删除账号</strong>。如果系统要求重新登录，请使用同一个账号后再确认删除。我们会删除共享账号及其订阅、收件箱与设备绑定，并结束该账号的登录会话。删除对客户端、小程序和网页门户同时生效。支持邮件独立于共享账号保存。如果你使用过 Apple 登录，删除后请按 <a href="https://support.apple.com/zh-cn/102571">Apple 的指引停止对海狸安管使用 Apple 登录</a>。</p>
<p>即使已经卸载应用，你也可以<a href="/hyperits-security/zh/account-deletion/">发邮件申请删除账号及相关数据</a>。</p>

<div class="contact">
<h2>隐私联系渠道</h2>
<p>如对本政策有疑问，或需要处理账号数据，请发邮件到 <a href="mailto:{EMAIL}">{EMAIL}</a>。</p>
</div>""",
        deletion=f"""<h2>删除海狸安管账号或数据</h2>
<p>你可以发邮件申请删除整个共享账号及其数据，也可以保留账号，只删除指定数据。即使已经卸载应用，这两类申请都可以通过邮件发起。</p>

<div class="contact">
<h2>发邮件申请删除</h2>
<ul>
<li><a href="mailto:{EMAIL}?subject={quote('海狸安管账号删除申请')}">申请删除账号及相关数据</a></li>
<li><a href="mailto:{EMAIL}?subject={quote('海狸安管指定数据删除申请')}">申请删除指定数据并保留账号</a></li>
</ul>
<p>两类申请均发至 {EMAIL}。</p>
<ol>
<li>请说明要删除整个账号还是指定数据。只删除指定数据时，请写明要移除哪些组件订阅、收件箱消息或通知设备绑定。</li>
<li>请说明使用过的平台和登录方式（微信或 Apple）。如果记得账号昵称，也请一并提供。如果已无法登录，请在邮件中说明。</li>
<li>客服会回复邮件，核实你对账号的控制权并确认删除范围。请勿在邮件中发送密码、一次性登录码、账号令牌或推送令牌。</li>
<li>删除完成后，客服会通过邮件确认。</li>
</ol>
</div>

<h2>会删除哪些数据</h2>
<p><strong>删除整个账号。</strong>我们会永久移除账号及关联的登录标识、组件订阅与偏好、收件箱消息与已读状态、设备绑定和登录会话。</p>
<p><strong>删除指定数据。</strong>我们会移除申请中指定的数据，你仍可使用共享账号。</p>
<p>删除适用于 Android、iOS、微信小程序和网页门户中的共享数据。</p>
<p>支持邮件独立于账号保存。邮件的用途见<a href="/hyperits-security/zh/privacy/">隐私政策</a>。</p>""",
    ),
}

HYPERITS_SECURITY_ROOTS = {"en": "/hyperits-security/", "zh": "/hyperits-security/zh/"}


def write(path: str, content: str) -> None:
    file = Path(__file__).parent / path.strip("/") / "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content, encoding="utf-8")


def write_app_pages(texts, roots, icon_url, *, support_suffix="", deletion_suffix=""):
    suffixes = {"support": support_suffix, "privacy": "privacy/"}
    if deletion_suffix:
        suffixes["deletion"] = deletion_suffix
    for language, text in texts.items():
        other = "zh" if language == "en" else "en"
        for kind, suffix in suffixes.items():
            deletion_link = ""
            if deletion_suffix:
                current = ' aria-current="page"' if kind == "deletion" else ""
                deletion_link = f'<a href="{roots[language]}{deletion_suffix}"{current}>{text["deletion_label"]}</a>\n'
            write(roots[language] + suffix, PAGE.format(
                lang=text["lang"], title=text[f"{kind}_title"], description=text[f"{kind}_description"],
                app_name=text["app_name"], icon_url=icon_url,
                tagline=text["tagline"], body=text[kind], copyright=COPYRIGHT,
                support_url=roots[language] + support_suffix, support_label=text["support_label"],
                support_current=' aria-current="page"' if kind == "support" else "",
                privacy_url=roots[language] + "privacy/", privacy_label=text["privacy_label"],
                privacy_current=' aria-current="page"' if kind == "privacy" else "",
                deletion_link=deletion_link,
                other_url=roots[other] + suffix, other_lang=text["other_lang"], other_label=text["other_label"],
            ))


write_app_pages(TEXT, ROOTS, "/screenshoteasy/icon.png")
write_app_pages(HYPERITS_SECURITY_TEXT, HYPERITS_SECURITY_ROOTS, "/hyperits-security/icon.png",
                support_suffix="support/", deletion_suffix="account-deletion/")

(Path(__file__).parent / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CastorWorks</title>
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<main>
<h2>Apps</h2>
<ul>
<li><a href="/zuneyra/">Zuneyra</a>: your personal offline music collection</li>
<li><a href="/screenshoteasy/">ScreenshotEasy</a>: capture, annotate, pin, and recognize text on your Mac</li>
<li><a href="/hyperits-security/support/">Hyperits Security / 海狸安管</a>: vulnerability alerts for the components you follow</li>
</ul>
<footer>{COPYRIGHT}</footer>
</main>
</body>
</html>
""", encoding="utf-8")
