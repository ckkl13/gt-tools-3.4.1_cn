from maya import OpenMayaUI as OpenMayaUI
import gt.core.version as core_version
import gt.ui.qt_import as ui_qt
import maya.cmds as cmds


def build_gui_about_gt_tools():
    """Creates "About" window for the GT Tools menu"""

    gt_version = core_version.get_installed_version()

    window_name = "build_gui_about_gt_tools"
    if cmds.window(window_name, exists=True):
        cmds.deleteUI(window_name, window=True)

    cmds.window(window_name, title="关于 - GT工具", mnb=False, mxb=False, s=True)
    cmds.window(window_name, e=True, s=True, wh=[1, 1])

    cmds.columnLayout("main_column", p=window_name)

    # Title Text
    cmds.separator(h=12, style="none")  # Empty Space
    cmds.rowColumnLayout(nc=1, cw=[(1, 310)], cs=[(1, 10)], p="main_column")  # Window Size Adjustment
    cmds.rowColumnLayout(nc=1, cw=[(1, 300)], cs=[(1, 10)], p="main_column")  # Title Column
    cmds.text("GT Tools", bgc=[0.4, 0.4, 0.4], fn="boldLabelFont", align="center")
    cmds.separator(h=10, style="none", p="main_column")  # Empty Space

    cmds.rowColumnLayout(nc=1, cw=[(1, 300)], cs=[(1, 10)], p="main_column")
    cmds.text(l="已安装版本: " + gt_version, align="center", fn="boldLabelFont")
    cmds.separator(h=5, style="none")  # Empty Space
    cmds.text(l="GT工具是Maya脚本的免费集合", align="center")

    cmds.separator(h=15, style="none")  # Empty Space
    cmds.text(l="关于:", align="center", fn="boldLabelFont")
    cmds.text(
        l="这是我为Autodesk Maya收集的脚本。\n"
        "这些脚本的创建目的是自动化、\n增"
        "强或简单地填补我发现Maya中\n缺少的功能细节。",
        align="center",
    )
    cmds.separator(h=15, style="none")  # Empty Space
    cmds.text(
        l="安装后，您可以找到一个下拉菜单，\n提供对各种相关工具的便捷访问。",
        align="center",
    )
    cmds.separator(h=5, style="none")  # Empty Space
    cmds.text(
        l="此菜单包含已组织的子菜单，\n包含相关工具。\n "
        "例如：建模、绑定、实用工具等...",
        align="center",
    )
    cmds.separator(h=15, style="none")  # Empty Space
    cmds.text(
        l="所有这些项目均按原样提供。\n您需要自行承担任何问题的责任。\n" "使用风险自负。",
        align="center",
    )
    cmds.separator(h=15, style="none")  # Empty Space
    cmds.text(l="希望这些脚本对您有帮助，\n就像它们对我一样。", align="center")
    cmds.separator(h=15, style="none")  # Empty Space
    cmds.rowColumnLayout(nc=2, cw=[(1, 140), (2, 140)], cs=[(1, 10), (2, 0)], p="main_column")
    cmds.text("Guilherme Trevisan  ")
    cmds.text(l='<a href="mailto:trevisangmw@gmail.com">TrevisanGMW@gmail.com</a>', hl=True, highlightColor=[1, 1, 1])
    cmds.rowColumnLayout(nc=2, cw=[(1, 140), (2, 140)], cs=[(1, 10), (2, 0)], p="main_column")
    cmds.separator(h=15, style="none")  # Empty Space
    cmds.text(l='<a href="https://github.com/TrevisanGMW">Github</a>', hl=True, highlightColor=[1, 1, 1])
    cmds.separator(h=7, style="none")  # Empty Space

    # Close Button
    cmds.rowColumnLayout(nc=1, cw=[(1, 300)], cs=[(1, 10)], p="main_column")
    cmds.separator(h=10, style="none")
    cmds.button(l="确定", h=30, c=lambda args: close_help_gui())
    cmds.separator(h=8, style="none")

    # Show and Lock Window
    cmds.showWindow(window_name)
    cmds.window(window_name, e=True, s=False)

    # Set Window Icon
    qw = OpenMayaUI.MQtUtil.findWindow(window_name)
    widget = ui_qt.shiboken.wrapInstance(int(qw), ui_qt.QtWidgets.QWidget)
    icon = ui_qt.QtGui.QIcon(":/question.png")
    widget.setWindowIcon(icon)

    def close_help_gui():
        if cmds.window(window_name, exists=True):
            cmds.deleteUI(window_name, window=True)
