#!/usr/bin/env python3
"""Apply Amperfy Ruby Edition visuals to upstream Amperfy 2026-11-17.

Copyright 2026. Released under GPL-3.0-or-later; see LICENSE.
The utility modifies only UI sources and app icons. No credentials are embedded.
"""
from __future__ import annotations
import argparse, json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARKER = "// RUBY EDITION THEME v1"
REF = "dd74c681e812caa73802b6092f4b786b1bb38b3c"

SWIFT_THEME = r'''

// RUBY EDITION THEME v1
// GPL-3.0-or-later. Design overlay for Amperfy by BLeeEZ.
@MainActor
private enum RubyPalette {
  static let ink = UIColor(red: 0.035, green: 0.004, blue: 0.013, alpha: 1)
  static let background = UIColor(red: 0.065, green: 0.009, blue: 0.022, alpha: 1)
  static let surface = UIColor(red: 0.145, green: 0.022, blue: 0.051, alpha: 1)
  static let ruby = UIColor(red: 0.93, green: 0.015, blue: 0.145, alpha: 1)
  static let glow = UIColor(red: 1.0, green: 0.18, blue: 0.32, alpha: 1)
  static let muted = UIColor(red: 0.71, green: 0.58, blue: 0.62, alpha: 1)

  static func install() {
    UIView.appearance().tintColor = ruby
    UINavigationBar.appearance().tintColor = ruby
    let nav = UINavigationBarAppearance()
    nav.configureWithOpaqueBackground()
    nav.backgroundColor = background
    nav.titleTextAttributes = [.foregroundColor: UIColor.white]
    nav.largeTitleTextAttributes = [.foregroundColor: UIColor.white]
    UINavigationBar.appearance().standardAppearance = nav
    UINavigationBar.appearance().scrollEdgeAppearance = nav
    UINavigationBar.appearance().compactAppearance = nav

    let tabs = UITabBarAppearance()
    tabs.configureWithOpaqueBackground()
    tabs.backgroundColor = background
    UITabBar.appearance().standardAppearance = tabs
    UITabBar.appearance().scrollEdgeAppearance = tabs
    UITabBar.appearance().tintColor = ruby
    UITabBar.appearance().unselectedItemTintColor = muted

    UITableView.appearance().backgroundColor = background
    UICollectionView.appearance().backgroundColor = background
    UITableView.appearance().separatorColor = surface
    UISlider.appearance().minimumTrackTintColor = ruby
    UIProgressView.appearance().progressTintColor = ruby
    UISwitch.appearance().onTintColor = ruby
    UISearchBar.appearance().tintColor = ruby
  }
}

/// Vector-drawn ruby wave backdrop. No music artwork or account data is altered.
final class RubyWaveBackgroundView: UIView {
  override init(frame: CGRect) {
    super.init(frame: frame)
    isOpaque = true
    isUserInteractionEnabled = false
    contentMode = .redraw
  }

  required init?(coder: NSCoder) { super.init(coder: coder) }

  override func draw(_ rect: CGRect) {
    guard let ctx = UIGraphicsGetCurrentContext() else { return }
    let gradientColors = [RubyPalette.ink.cgColor, RubyPalette.background.cgColor,
      UIColor(red: 0.15, green: 0.01, blue: 0.045, alpha: 1).cgColor] as CFArray
    if let gradient = CGGradient(colorsSpace: CGColorSpaceCreateDeviceRGB(),
                                 colors: gradientColors, locations: [0, 0.6, 1]) {
      ctx.drawLinearGradient(gradient, start: CGPoint(x: 0, y: 0),
                             end: CGPoint(x: 0, y: rect.height), options: [])
    }
    let w = rect.width
    let h = rect.height
    for wave in 0..<4 {
      let shift = CGFloat(wave) * 13.0
      let y = h * 0.23 + shift
      let path = UIBezierPath()
      path.move(to: CGPoint(x: -w * 0.12, y: y + 34))
      path.addCurve(to: CGPoint(x: w * 0.52, y: y + 8),
                    controlPoint1: CGPoint(x: w * 0.13, y: y - 70),
                    controlPoint2: CGPoint(x: w * 0.28, y: y + 89))
      path.addCurve(to: CGPoint(x: w * 1.12, y: y - 8),
                    controlPoint1: CGPoint(x: w * 0.81, y: y - 102),
                    controlPoint2: CGPoint(x: w * 0.93, y: y + 60))
      path.lineWidth = wave == 0 ? 2.2 : 1.0
      RubyPalette.glow.withAlphaComponent(0.55 - CGFloat(wave) * 0.12).setStroke()
      path.stroke()
    }
  }
}
'''
# RubyPalette and RubyWaveBackgroundView are file-private because they live in AppDelegate.swift.
# Other files instead use UIColor literal values to avoid pbxproj source membership changes.
COLOR = 'UIColor(red: 0.93, green: 0.015, blue: 0.145, alpha: 1)'
BG = 'UIColor(red: 0.065, green: 0.009, blue: 0.022, alpha: 1)'
SURFACE = 'UIColor(red: 0.145, green: 0.022, blue: 0.051, alpha: 1)'


def patch(root: Path, rel: str, old: str, new: str, *, times: int = 1):
    p = root / rel
    if not p.is_file():
        raise RuntimeError(f"File mancante: {rel}")
    s = p.read_text(encoding="utf-8")
    if new in s:  # idempotent on second run
        print("già aggiornato", rel)
        return
    count = s.count(old)
    if count < times:
        raise RuntimeError(f"Ancora da adattare alla versione upstream: {rel} (pattern {old[:90]!r}, {count}/{times})")
    s = s.replace(old, new, times)
    p.write_text(s, encoding="utf-8")
    print("aggiornato", rel)


def apply(root: Path):
    if not (root / "Amperfy.xcodeproj/project.pbxproj").exists():
        raise RuntimeError("Percorso errato: serve la cartella radice del repository Amperfy")

    path = root / "Amperfy/AppDelegate.swift"
    content = path.read_text(encoding="utf-8")
    if MARKER not in content:
        patch(root, "Amperfy/AppDelegate.swift",
              "  func configureDefaultNavigationBarStyle() {\n    UINavigationBar.appearance().shadowImage = UIImage()\n  }",
              "  func configureDefaultNavigationBarStyle() {\n    UINavigationBar.appearance().shadowImage = UIImage()\n    RubyPalette.install()\n  }")
        patch(root, "Amperfy/AppDelegate.swift",
              "  func setAppTheme(color: UIColor) {\n    UIView.appearance().tintColor = color\n  }",
              "  func setAppTheme(color: UIColor) {\n    // Ruby Edition keeps one consistent theme when switching accounts.\n    UIView.appearance().tintColor = RubyPalette.ruby\n  }")
        with path.open("a", encoding="utf-8") as fp:
            fp.write(SWIFT_THEME)
        print("aggiunto RubyPalette / RubyWaveBackgroundView")

    # Force dark visuals at the WINDOW level, including login / all navigation stacks.
    patch(root, "Amperfy/SceneDelegate.swift",
          "    window = UIWindow(windowScene: windowScene)\n    appDelegate.window = window",
          "    window = UIWindow(windowScene: windowScene)\n    window?.overrideUserInterfaceStyle = .dark\n    window?.tintColor = " + COLOR + "\n    appDelegate.window = window")

    # Home: cards on ruby glass and decorative wave backdrop behind scroll content.
    patch(root, "Amperfy/Screens/ViewController/HomeVC.swift",
          "    collectionView.backgroundColor = .systemBackground",
          "    collectionView.backgroundColor = " + BG + "\n    collectionView.backgroundView = RubyWaveBackgroundView(frame: .zero)")
    patch(root, "Amperfy/Screens/ViewController/HomeVC.swift",
          "      ) as! AlbumCollectionCell\n      cell.display(",
          "      ) as! AlbumCollectionCell\n      cell.contentView.layer.cornerRadius = 16\n      cell.contentView.layer.masksToBounds = true\n      cell.contentView.backgroundColor = " + SURFACE + "\n      cell.display(")

    # Global color changes without changing server, playback, persistence or API logic.
    patch(root, "Amperfy/Screens/ViewController/LibraryVC.swift",
          "    config.backgroundColor = .systemBackground",
          "    config.backgroundColor = " + BG)
    patch(root, "Amperfy/Screens/ViewController/LibraryVC.swift",
          "    super.viewDidLoad()\n    navigationController?.navigationBar.prefersLargeTitles = true",
          "    super.viewDidLoad()\n    collectionView.backgroundColor = " + BG + "\n    collectionView.backgroundView = RubyWaveBackgroundView(frame: .zero)\n    navigationController?.navigationBar.prefersLargeTitles = true")

    # Player artwork stays authentic; the surrounding player gradient stays ruby.
    pathv = "Amperfy/Screens/Player/PopupPlayer+Visuals.swift"
    src = (root / pathv).read_text(encoding="utf-8")
    original = """    artworkGradientColors = (try? artwork.dominantColors(max: 2)) ?? [
      themePreference.asColor,
      UIColor.systemBackground,
    ]"""
    new = """    artworkGradientColors = [
      UIColor(red: 0.55, green: 0.015, blue: 0.095, alpha: 1),
      UIColor(red: 0.065, green: 0.009, blue: 0.022, alpha: 1),
    ]"""
    patch(root,pathv,original,new)
    patch(root,"Amperfy/Screens/Player/PlayerControlView.swift",
          "    playerHandler = PlayerUIHandler(player: player, style: .popupPlayer)\n\n    playButton.imageView?.tintColor = .label",
          "    playerHandler = PlayerUIHandler(player: player, style: .popupPlayer)\n\n    timeSlider.minimumTrackTintColor = " + COLOR + "\n    timeSlider.maximumTrackTintColor = " + SURFACE + "\n    playButton.backgroundColor = " + COLOR + "\n    playButton.layer.cornerRadius = 32\n    playButton.layer.masksToBounds = true\n    playButton.imageView?.tintColor = .white")

    patch(root,"Amperfy/Screens/ViewController/TabBarVC.swift",
          "    miniPlayer!.configureForiOS()",
          "    miniPlayer!.configureForiOS()\n    miniPlayer!.glassContainer.layer.cornerRadius = 16\n    miniPlayer!.glassContainer.layer.borderWidth = 0.8\n    miniPlayer!.glassContainer.layer.borderColor = " + COLOR + ".withAlphaComponent(0.35).cgColor")

    for rel in ("Amperfy/Screens/View/PlaylistTableCell.swift", "Amperfy/Screens/View/GenericTableCell.swift"):
        patch(root, rel, "    backgroundColor = .systemBackground", "    backgroundColor = " + SURFACE)

    # Matching app icon in the modern Xcode 26 Icon Composer format.
    icon_dir = root / "AmperfyKit/Assets/AmperfyAppIcon.icon"
    icon_json = icon_dir / "icon.json"
    d = json.loads(icon_json.read_text(encoding="utf-8"))
    d["fill"]["automatic-gradient"] = "extended-srgb:0.052,0.004,0.018,1.00000"
    for group in d.get("groups",[]):
        for layer in group.get("layers",[]):
            if layer.get("image-name") == "Logo.png":
                layer["position"] = {"scale":1,"translation-in-points":[0,0]}
                layer["glass"] = False
    for group in d.get("groups",[]):
        if "translucency" in group:
            group["translucency"]["enabled"] = False
    icon_json.write_text(json.dumps(d, indent=2) + "\n",encoding="utf-8")
    shutil.copy2(HERE / "assets/RubyLogo.png", icon_dir / "Assets/Logo.png")

    # Update default app icon previews in the Settings icon picker too.
    preview = root / "AmperfyKit/Assets/Assets.xcassets/AmperfyAppIconPreview.imageset"
    for filename in ("AmperfyAppIconPreview.png", "AmperfyAppIconPreview@1x.png", "AmperfyAppIconPreview@3x.png",
                     "AmperfyAppIconPreviewDark.png", "AmperfyAppIconPreviewDark@1x.png", "AmperfyAppIconPreviewDark@3x.png"):
        dest = preview / filename
        if dest.exists():
            pixels = 180 if "@3x" in filename else 60 if "@1x" in filename else 120
            shutil.copy2(HERE / f"assets/RubyIcon{pixels}.png", dest)

    print("\nRuby Edition: patch applicata. Prossimo passo: Xcode 26 -> build / signing su Mac.")


def main():
    parser=argparse.ArgumentParser(description="Applica Ruby Edition a un clone Amperfy")
    parser.add_argument("repository",type=Path,help="Percorso del clone ufficiale Amperfy")
    args=parser.parse_args()
    try:
        apply(args.repository.expanduser().resolve())
    except Exception as e:
        print("ERRORE:",e,file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
