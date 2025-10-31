"""
 Main Maya Menu - GT Tools Menu - Creates a menu to call scripts from the GT Tools Package
 github.com/TrevisanGMW/gt-tools - 2020-03-03
"""

from gt.core.version import get_package_version
import gt.ui.resource_library as ui_res_lib
from gt.core.prefs import PackagePrefs
from gt.ui.maya_menu import MayaMenu
import logging
import sys

# Setup  Logger
logging.basicConfig()
logger = logging.getLogger(__name__)

MENU_NAME = "GT Tools"
IMPORT_TOOL = "from gt.utils.system import initialize_tool\n"
IMPORT_UTIL = "from gt.utils.system import initialize_utility\n"


def _rebuild_menu(*args):
    """
    Rebuilds the menu.
    Args:
       *args: Variable number of arguments. Not used, only logged as debug.
    """
    logger.debug(f"Args: {str(args)}")
    sys.stdout.write("Re-building GT Tools Menu...\n")
    load_menu()


def unload_menu(*args):
    """
    Unloads the menu by deleting it (if found)
    Args:
        *args: Variable number of arguments. Not used, only logged as debug.
    """
    logger.debug(f"Args: {str(args)}")
    menu = MayaMenu(MENU_NAME)
    menu.delete_menu()


def load_menu(*args):
    """
    Loads the package drop-down menu with various submenus and menu items.
    Args:
        *args: Variable number of arguments. Not used, only logged as debug.
    Returns:
        str: The path of the created menu.
    """
    logger.debug(f"Args: {str(args)}")
    package_version = get_package_version() or "?.?.?"

    menu = MayaMenu(MENU_NAME)
    # ------------------------------------ General / Tools ------------------------------------
    menu.add_sub_menu("常规", icon=ui_res_lib.Icon.root_general, parent_to_root=True)
    menu.add_menu_item(
        label="属性转Python",
        command=IMPORT_TOOL + 'initialize_tool("attributes_to_python")',
        tooltip="将属性转换为Python代码。TRS通道或用户定义的属性。",
        icon=ui_res_lib.Icon.tool_attributes_to_python,
    )
    menu.add_menu_item(
        label="颜色管理器",
        command=IMPORT_TOOL + 'initialize_tool("color_manager")',
        tooltip="快速更改对象和对象名称（大纲视图）颜色的工具。",
        icon=ui_res_lib.Icon.tool_color_manager_roller,
    )
    menu.add_menu_item(
        label="大纲视图排序器",
        command=IMPORT_TOOL + 'initialize_tool("outliner_sorter")',
        tooltip="管理大纲视图中元素的顺序。",
        icon=ui_res_lib.Icon.tool_outliner_sorter,
    )
    menu.add_menu_item(
        label="路径管理器",
        command=IMPORT_TOOL + 'initialize_tool("path_manager")',
        tooltip="用于管理和修复多个节点路径的脚本。",
        icon=ui_res_lib.Icon.tool_path_manager,
    )
    menu.add_menu_item(
        label="重命名器",
        command=IMPORT_TOOL + 'initialize_tool("renamer")',
        tooltip="用于重命名多个对象的脚本。",
        icon=ui_res_lib.Icon.tool_renamer,
    )
    menu.add_menu_item(
        label="渲染检查清单",
        command=IMPORT_TOOL + 'initialize_tool("render_checklist")',
        tooltip="执行一系列检查以检测经常被意外忽略/未注意到的常见问题。",
        icon=ui_res_lib.Icon.tool_render_checklist,
    )
    menu.add_menu_item(
        label="选择管理器",
        command=IMPORT_TOOL + 'initialize_tool("selection_manager")',
        tooltip="管理或创建自定义选择。",
        icon=ui_res_lib.Icon.tool_selection_manager,
    )
    menu.add_menu_item(
        label="传输变换",
        command=IMPORT_TOOL + 'initialize_tool("transfer_transforms")',
        tooltip="用于快速在对象之间传输平移、旋转和缩放的脚本。",
        icon=ui_res_lib.Icon.tool_transfer_transforms,
    )
    menu.add_menu_item(
        label="世界空间烘焙器",
        command=IMPORT_TOOL + 'initialize_tool("world_space_baker")',
        tooltip="用于获取和设置平移和旋转世界空间数据的脚本。",
        icon=ui_res_lib.Icon.tool_world_space_baker,
    )

    # ------------------------------------ Curves ------------------------------------
    menu.add_sub_menu("曲线", icon=ui_res_lib.Icon.root_curves, parent_to_root=True)
    menu.add_menu_item(
        label="曲线库",
        command=IMPORT_TOOL + 'initialize_tool("curve_library")',
        tooltip="打开曲线库工具。",
        icon=ui_res_lib.Icon.tool_crv_library,
    )
    menu.add_menu_item(
        label="曲线转Python",
        command=IMPORT_TOOL + 'initialize_tool("curve_to_python")',
        tooltip="提取Python代码以重新创建或重塑曲线。",
        icon=ui_res_lib.Icon.tool_crv_python,
    )
    menu.add_menu_item(
        label="生成文本曲线",
        command=IMPORT_TOOL + 'initialize_tool("shape_text_to_curve")',
        tooltip="生成包含产生单词/文本所需的所有形状的单一曲线。",
        icon=ui_res_lib.Icon.tool_crv_text,
    )

    menu.add_divider(divider_label="实用工具")  # Utility Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="合并曲线",
        command=IMPORT_UTIL + 'initialize_utility("curve", "selected_curves_combine")',
        tooltip="通过将所有形状对象移动到单个变换内来合并曲线。",
        icon=ui_res_lib.Icon.util_crv_combine,
    )
    menu.add_menu_item(
        label="分离曲线",
        command=IMPORT_UTIL + 'initialize_utility("curve", "selected_curves_separate")',
        tooltip="通过将每个形状对象移动到各自分离的变换来分离曲线。",
        icon=ui_res_lib.Icon.util_crv_separate,
    )

    # ------------------------------------ Modeling ------------------------------------
    menu.add_sub_menu("建模", icon=ui_res_lib.Icon.root_modeling, parent_to_root=True)
    menu.add_menu_item(
        label="网格库",
        command=IMPORT_TOOL + 'initialize_tool("mesh_library")',
        tooltip="打开网格库工具。",
        icon=ui_res_lib.Icon.tool_mesh_library,
    )
    menu.add_menu_item(
        label="传输UV",
        command=IMPORT_TOOL + 'initialize_tool("transfer_uvs")',
        tooltip="用于导出/导入UV以及在对象之间传输UV的脚本。",
        icon=ui_res_lib.Icon.tool_transfer_uvs,
    )

    menu.add_divider(divider_label="实用工具")  # Utility Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="预览所有UDIM",
        command=IMPORT_UTIL + 'initialize_utility("display", "generate_udim_previews")',
        tooltip="为所有文件节点生成UDIM预览。",
        icon=ui_res_lib.Icon.util_mod_load_udims,
    )
    menu.add_menu_item(
        label="转换Bif为网格",
        command=IMPORT_UTIL + 'initialize_utility("mesh", "convert_bif_to_mesh")',
        tooltip="将Bifrost几何体转换为Maya几何体（网格）。"
        "如果用于体积或粒子，输出将为空。",
        icon=ui_res_lib.Icon.util_mod_bif_to_mesh,
    )

    menu.add_divider(divider_label="复制/粘贴工具")  # Material Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="复制材质",
        command=IMPORT_UTIL + 'initialize_utility("misc", "material_copy")',
        tooltip="将材质复制到剪贴板。",
        icon=ui_res_lib.Icon.util_mod_copy_material,
    )
    menu.add_menu_item(
        label="粘贴材质",
        command=IMPORT_UTIL + 'initialize_utility("misc", "material_paste")',
        tooltip="从剪贴板粘贴材质。",
        icon=ui_res_lib.Icon.util_mod_paste_material,
    )
    # ------------------------------------ Rigging ------------------------------------
    menu.add_sub_menu("绑定", icon=ui_res_lib.Icon.root_rigging, parent_to_root=True)
    menu.add_menu_item(
        label="双足自动绑定器",
        command=IMPORT_TOOL + 'initialize_tool("biped_rigger_legacy")',
        tooltip="用于创建双足绑定的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_auto_rigger_legacy,
    )
    menu.add_menu_item(
        label="双足绑定界面",
        command=IMPORT_TOOL + 'initialize_tool("biped_rigger_legacy", "launch_biped_rig_interface")',
        tooltip="GT双足自动绑定器的自定义绑定界面。",
        icon=ui_res_lib.Icon.tool_rig_interface,
    )
    menu.add_menu_item(
        label="重定向助手",
        command=IMPORT_TOOL + 'initialize_tool("biped_rigger_legacy", "launch_retarget_assistant")',
        tooltip="带有HumanIK补丁的脚本。",
        icon=ui_res_lib.Icon.tool_retarget_assistant,
    )
    menu.add_menu_item(
        label="游戏FBX导出器",
        command=IMPORT_TOOL + 'initialize_tool("biped_rigger_legacy", "launch_game_exporter")',
        tooltip="用于导出实时FBX文件的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_game_fbx_exporter,
    )

    menu.add_divider()  # General Rigging Tools +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="添加偏移变换",
        command=IMPORT_TOOL + 'initialize_tool("add_offset_transform")',
        tooltip="生成可用作绑定/动画变换层的偏移变换。",
        icon=ui_res_lib.Icon.tool_add_inbetween,
    )
    menu.add_menu_item(
        label="添加正弦属性",
        command=IMPORT_TOOL + 'initialize_tool("sine_attributes")',
        tooltip="无需使用第三方插件或表达式即可创建正弦函数。",
        icon=ui_res_lib.Icon.tool_sine_attributes,
    )
    menu.add_menu_item(
        label="连接属性",
        command=IMPORT_TOOL + 'initialize_tool("connect_attributes")',
        tooltip="用于连接多个属性的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_connect_attributes,
    )
    menu.add_menu_item(
        label="创建自动FK",
        command=IMPORT_TOOL + 'initialize_tool("create_auto_fk")',
        tooltip="用于创建FK控制曲线的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_create_fk,
    )
    menu.add_menu_item(
        label="创建测试关键帧",
        command=IMPORT_TOOL + 'initialize_tool("create_testing_keys")',
        tooltip="用于创建测试关键帧的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_testing_keys,
    )
    menu.add_menu_item(
        label="影响对象转Python",
        command=IMPORT_TOOL + 'initialize_tool("influences_to_python")',
        tooltip="生成用于选择影响（绑定）关节的Python代码。",
        icon=ui_res_lib.Icon.tool_influence_joints,
    )
    menu.add_menu_item(
        label="制作IK拉伸",
        command=IMPORT_TOOL + 'initialize_tool("make_ik_stretchy")',
        tooltip="使IK系统具有拉伸功能的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_make_ik_stretchy,
    )
    menu.add_menu_item(
        label="镜像簇工具",
        command=IMPORT_TOOL + 'initialize_tool("mirror_cluster_tool")',
        tooltip="用于镜像簇的自动化解决方案。",
        icon=ui_res_lib.Icon.tool_mirror_cluster,
    )
    menu.add_menu_item(
        label="变形属性",
        command=IMPORT_TOOL + 'initialize_tool("morphing_attributes")',
        tooltip="创建属性来驱动选定的混合形状。",
        icon=ui_res_lib.Icon.tool_morphing_attributes,
    )
    menu.add_menu_item(
        label="变形工具",
        command=IMPORT_TOOL + 'initialize_tool("morphing_utilities")',
        tooltip="变形工具（混合形状）。",
        icon=ui_res_lib.Icon.tool_morphing_utils,
    )
    menu.add_menu_item(
        label="定向关节",
        command=IMPORT_TOOL + 'initialize_tool("orient_joints")',
        tooltip="以更可预测的方式定向关节。",
        icon=ui_res_lib.Icon.tool_orient_joints,
    )
    menu.add_menu_item(
        label="带状工具",
        command=IMPORT_TOOL + 'initialize_tool("ribbon_tool")',
        tooltip="使用现有对象或独立创建带状设置。",
        icon=ui_res_lib.Icon.tool_ribbon,
    )
    menu.add_divider()  # General Rigging Tools +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="Rivet Locator",
        command=IMPORT_UTIL + 'initialize_utility("constraint", "create_rivet")',
        tooltip="Creates a rivet between two polygon edges or on a surface point",
        icon=ui_res_lib.Icon.util_rivet,
    )

    # ------------------------------------ Utilities ------------------------------------
    menu.add_sub_menu("实用工具", icon=ui_res_lib.Icon.root_utilities, parent_to_root=True)
    menu.add_menu_item(
        label="重新加载文件",
        command=IMPORT_UTIL + 'initialize_utility("scene", "force_reload_file")',
        tooltip="强制重新打开已打开的文件。（更改将被忽略）",
        icon=ui_res_lib.Icon.util_reload_file,
    )
    menu.add_menu_item(
        label="打开文件目录",
        command=IMPORT_UTIL + 'initialize_utility("scene", "open_file_dir")',
        tooltip="打开场景所在的目录。",
        icon=ui_res_lib.Icon.util_open_dir,
    )

    menu.add_divider(divider_label="常规实用工具")  # General +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="完整HUD切换",
        command=IMPORT_UTIL + 'initialize_utility("display", "toggle_full_hud")',
        tooltip="根据大多数HUD选项的状态切换大部分抬头显示器（HUD）选项。"
        "（关闭时保持默认元素不变）",
        icon=ui_res_lib.Icon.util_hud_toggle,
    )
    menu.add_menu_item(
        label="选择非唯一对象",
        command=IMPORT_UTIL + 'initialize_utility("selection", "select_non_unique_objects")',
        tooltip="选择所有具有相同短名称的对象。（非唯一对象）",
        icon=ui_res_lib.Icon.util_sel_non_unique,
    )
    menu.add_menu_item(
        label="设置关节名称为标签",
        command=IMPORT_UTIL + 'initialize_utility("display", "set_joint_name_as_label")',
        tooltip="将选定关节的标签设置为与其短名称相同。",
        icon=ui_res_lib.Icon.util_joint_to_label,
    )
    menu.add_menu_item(
        label="统一LRA切换",
        command=IMPORT_UTIL + 'initialize_utility("display", "toggle_uniform_lra")',
        tooltip="根据大多数选定对象的当前状态，使局部旋转轴的可见性在选定对象之间保持一致。",
        icon=ui_res_lib.Icon.util_lra_toggle,
    )
    menu.add_menu_item(
        label="统一关节标签切换",
        command=IMPORT_UTIL + 'initialize_utility("display", "toggle_uniform_jnt_label")',
        tooltip="根据大多数关节的当前状态，使关节标签的可见性保持一致。",
        icon=ui_res_lib.Icon.util_joint_label_toggle,
    )
    menu.add_menu_item(
        label="显示默认通道",
        command=IMPORT_UTIL + 'initialize_utility("attr", ' '"selection_unhide_default_channels")',
        tooltip="显示选定对象的默认通道。"
        "（默认通道：平移、旋转、缩放和可见性）",
        icon=ui_res_lib.Icon.util_unhide_trs,
    )
    menu.add_menu_item(
        label="解锁默认通道",
        command=IMPORT_UTIL + 'initialize_utility("attr", ' '"selection_unlock_default_channels")',
        tooltip="解锁选定对象的默认通道。"
        "（默认通道：平移、旋转、缩放和可见性）",
        icon=ui_res_lib.Icon.util_unlock_trs,
    )

    menu.add_divider(divider_label="转换实用工具")  # Convert Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="关节转网格",
        command=IMPORT_UTIL + 'initialize_utility("joint", "convert_joints_to_mesh")',
        tooltip="将关节转换为网格。（在向其他应用程序发送引用时很有用）",
        icon=ui_res_lib.Icon.util_convert_joint_mesh,
    )
    menu.add_menu_item(
        label="转换为定位器",
        command=IMPORT_UTIL + 'initialize_utility("transform", "convert_transforms_to_locators")',
        tooltip="将变换转换为定位器。功能不影响选定对象。",
        icon=ui_res_lib.Icon.util_convert_loc,
    )

    menu.add_divider(divider_label="引用实用工具")  # References Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="导入引用",
        command=IMPORT_UTIL + 'initialize_utility("reference", "references_import")',
        tooltip="导入所有引用。",
        icon=ui_res_lib.Icon.util_ref_import,
    )
    menu.add_menu_item(
        label="移除引用",
        command=IMPORT_UTIL + 'initialize_utility("reference", "references_remove")',
        tooltip="移除所有引用。",
        icon=ui_res_lib.Icon.util_ref_remove,
    )

    menu.add_divider(divider_label="轴心实用工具")  # Pivot Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="移动轴心到顶部",
        command=IMPORT_UTIL + 'initialize_utility("transform", "move_pivot_top")',
        tooltip="将轴心点移动到每个选定对象边界框的顶部。",
        icon=ui_res_lib.Icon.util_pivot_top,
    )
    menu.add_menu_item(
        label="移动轴心到底部",
        command=IMPORT_UTIL + 'initialize_utility("transform", "move_pivot_base")',
        tooltip="将轴心点移动到每个选定对象边界框的底部。",
        icon=ui_res_lib.Icon.util_pivot_bottom,
    )
    menu.add_menu_item(
        label="移动对象到原点",
        command=IMPORT_UTIL + 'initialize_utility("transform", "move_selection_to_origin")',
        tooltip="根据轴心点将选定对象移动到原点。",
        icon=ui_res_lib.Icon.util_move_origin,
    )

    menu.add_divider(divider_label="重置实用工具")  # Reset Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="重置变换",
        command=IMPORT_UTIL + 'initialize_utility("transform", "reset_transforms")',
        tooltip="重置变换。检查传入连接，如果没有则将属性设置为0。"
        "目前影响关节、网格和变换。（仅旋转）",
        icon=ui_res_lib.Icon.util_reset_transforms,
    )
    menu.add_menu_item(
        label="重置关节显示",
        command=IMPORT_UTIL + 'initialize_utility("display", "reset_joint_display")',
        tooltip="将所有关节的半径属性重置为1，然后将全局"
        "乘数（jointDisplayScale）重置为1。",
        icon=ui_res_lib.Icon.util_reset_jnt_display,
    )
    menu.add_menu_item(
        label='重置"persp"相机',
        command=IMPORT_UTIL + 'initialize_utility("camera", "reset_persp_shape_attributes")',
        tooltip="如果persp相机存在（默认相机），重置其属性。",
        icon=ui_res_lib.Icon.util_reset_persp,
    )

    menu.add_divider(divider_label="删除实用工具")  # Delete Section +++++++++++++++++++++++++++++++++
    menu.add_menu_item(
        label="删除自定义属性",
        command=IMPORT_UTIL + 'initialize_utility("attr", ' '"selection_delete_user_defined_attrs")',
        tooltip="删除在选定对象上找到的用户定义（自定义）属性。",
        icon=ui_res_lib.Icon.util_delete_custom_attr,
    )
    menu.add_menu_item(
        label="删除命名空间",
        command=IMPORT_UTIL + 'initialize_utility("namespace", "delete_namespaces")',
        tooltip="删除场景中的所有命名空间。",
        icon=ui_res_lib.Icon.util_delete_ns,
    )
    menu.add_menu_item(
        label="删除显示层",
        command=IMPORT_UTIL + 'initialize_utility("display", "delete_display_layers")',
        tooltip="删除所有显示层。",
        icon=ui_res_lib.Icon.util_delete_display_layers,
    )
    menu.add_menu_item(
        label="删除未使用节点",
        command=IMPORT_UTIL + 'initialize_utility("cleanup", "delete_unused_nodes")',
        tooltip="删除未使用的节点。",
        icon=ui_res_lib.Icon.util_delete_unused_nodes,
    )
    menu.add_menu_item(
        label="删除Nucleus节点",
        command=IMPORT_UTIL + 'initialize_utility("cleanup", "delete_nucleus_nodes")',
        tooltip="删除与粒子相关的所有节点。" "（Nucleus、nHair、nCloth、nConstraints、Emitter等...）",
        icon=ui_res_lib.Icon.util_delete_nucleus_nodes,
    )
    menu.add_menu_item(
        label="删除关键帧",
        command=IMPORT_UTIL + 'initialize_utility("anim", "delete_time_keyframes")',
        tooltip='删除所有"animCurveTA"类型的节点（关键帧）。',
        icon=ui_res_lib.Icon.util_delete_keyframes,
    )

    # ------------------------------------ Miscellaneous ------------------------------------
    menu.add_sub_menu("杂项", icon=ui_res_lib.Icon.root_miscellaneous, parent_to_root=True)
    menu.add_menu_item(
        label="启动加速器",
        command=IMPORT_TOOL + 'initialize_tool("startup_booster")',
        tooltip="通过管理Maya启动时加载的插件来改善启动时间。",
        icon=ui_res_lib.Icon.tool_startup_booster,
    )
    menu.add_menu_item(
        label="fSpy导入器",
        command=IMPORT_TOOL + 'initialize_tool("fspy_importer")',
        tooltip="导入从fSpy（相机匹配软件）导出的JSON数据。",
        icon=ui_res_lib.Icon.tool_fspy_importer,
    )
    menu.add_menu_item(
        label="Maya到Discord",
        command=IMPORT_TOOL + 'initialize_tool("maya_to_discord")',
        tooltip="使用Discord Webhook将图像和视频（预览）从Maya发送到Discord，"
        "以连接两个程序。",
        icon=ui_res_lib.Icon.tool_maya_to_discord,
    )
    menu.add_menu_item(
        label="渲染计算器",
        command=IMPORT_TOOL + 'initialize_tool("render_calculator")',
        tooltip="帮助计算渲染图像序列需要多长时间。",
        icon=ui_res_lib.Icon.tool_render_calculator,
    )
    # ------------------------------------ Development ------------------------------------
    if PackagePrefs().is_dev_menu_visible():
        menu.add_sub_menu("开发", icon=ui_res_lib.Icon.root_dev, parent_to_root=True)
        menu.add_menu_item(
            label="资源库",
            command=IMPORT_TOOL + 'initialize_tool("resource_library")',
            tooltip="打开资源库工具。" "包含颜色、包图标和Maya图标的库。",
            icon=ui_res_lib.Icon.tool_resource_library,
        )
        menu.add_menu_item(
            label="示例工具",
            command=IMPORT_TOOL + 'initialize_tool("sample_tool")',
            tooltip="打开示例工具。",
            icon=ui_res_lib.Icon.dev_screwdriver,
        )
        menu.add_menu_item(
            label="自动绑定器",
            command=IMPORT_TOOL + 'initialize_tool("auto_rigger")',
            tooltip="打开自动绑定器。",
            icon=ui_res_lib.Icon.tool_auto_rigger,
        )
        menu.add_divider(divider_label="曲线")  # Curve Thumbnails Section +++++++++++++++++++++++++++++++++
        menu.add_menu_item(
            label="为选择添加缩略图元数据",
            command="from gt.core.curve import add_thumbnail_metadata_attr_to_selection\n"
            "add_thumbnail_metadata_attr_to_selection()\n",
            tooltip="为选择添加缩略图元数据属性。",
            icon=ui_res_lib.Icon.dev_filter,
        )
        menu.add_menu_item(
            label="从选择写入曲线文件",
            command="from gt.core.curve import write_curve_files_from_selection\n"
            "write_curve_files_from_selection()\n",
            tooltip="将曲线数据属性写入桌面文件夹。",
            icon=ui_res_lib.Icon.dev_binary,
        )
        menu.add_menu_item(
            label="获取包CRV文件到Python",
            command="from gt.core.curve import print_code_for_crv_files\n"
            "print_code_for_crv_files(use_output_window=True)\n",
            tooltip='获取用于从"Curves"类调用曲线的Python行。',
            icon=ui_res_lib.Icon.dev_binary,
        )
        menu.add_menu_item(
            label="渲染包曲线缩略图",
            command="from gt.core.curve import generate_package_curves_thumbnails\n"
            "generate_package_curves_thumbnails()\n",
            tooltip="将包曲线的缩略图渲染到桌面文件夹。",
            icon=ui_res_lib.Icon.dev_picker,
        )
        menu.add_divider(divider_label="常规")  # Misc Section +++++++++++++++++++++++++++++++++
        menu.add_menu_item(
            label="拍摄视口快照",
            command="from gt.utils.system import get_desktop_path, get_formatted_time\n"
            "from gt.core.playblast import render_viewport_snapshot\nimport sys\n"
            "file_path = render_viewport_snapshot(get_formatted_time(format_str="
            '"Snapshot %Y-%m-%d %H%M%S"), get_desktop_path())\nif file_path:\n\t'
            "sys.stdout.write(f'\\nSnapshot written to: \"{file_path}\"')",
            tooltip="将视口快照保存到桌面。",
            icon=ui_res_lib.Icon.dev_picker,
        )
        menu.add_menu_item(
            label="静默检查更新",
            command=IMPORT_TOOL + 'initialize_tool("package_updater", "silently_check_for_updates")',
            tooltip="静默检查更新。",
            icon=ui_res_lib.Icon.dev_git_pull_request,
        )
        menu.add_menu_item(
            label="获取已加载包位置",
            command="from gt.core.session import get_module_path\n"
            "from gt.utils.system import open_file_dir\n"
            'open_file_dir(get_module_path(module_name="gt", verbose=True))\n',
            tooltip="获取已加载包的路径位置。",
            icon=ui_res_lib.Icon.dev_code,
        )
        menu.add_divider(divider_label="危险操作")  # Misc Section +++++++++++++++++++++++++++++++++
        menu.add_menu_item(
            label="跳过菜单创建切换",
            command="from gt.core.prefs import toggle_skip_menu_creation\n" "toggle_skip_menu_creation()\n",
            tooltip="切换跳过菜单创建设置。",
            icon=ui_res_lib.Icon.dev_code,
        )
        menu.add_menu_item(
            label="清除包设置",
            command="from gt.core.prefs import purge_package_settings\n" "purge_package_settings()\n",
            tooltip="清除所有包设置。",
            icon=ui_res_lib.Icon.dev_trash,
        )
    # ------------------------------------ About/Help ------------------------------------
    menu.add_divider(parent_to_root=True)
    menu.add_sub_menu("帮助", icon=ui_res_lib.Icon.root_help, parent_to_root=True)
    menu.add_menu_item(
        label="关于",
        command=IMPORT_TOOL + 'initialize_tool("package_setup", "open_about_window")',
        tooltip="打开关于菜单。",
        icon=ui_res_lib.Icon.misc_about,
    )
    _rebuild_menu_command = "from gt.tools.package_setup.gt_tools_maya_menu import _rebuild_menu\n_rebuild_menu()"
    menu.add_menu_item(
        label="重建菜单",
        command=_rebuild_menu_command,
        tooltip="重新创建此菜单，并执行重新哈希以获取任何新脚本。",
        icon=ui_res_lib.Icon.misc_rebuild_menu,
    )
    menu.add_menu_item(
        label="检查更新",
        command=IMPORT_TOOL + 'initialize_tool("package_updater")',
        tooltip="通过比较当前版本与最新版本来检查更新。",
        icon=ui_res_lib.Icon.tool_package_updater,
    )
    menu.add_menu_item(
        label="开发菜单切换",
        command="from gt.core.prefs import toggle_dev_sub_menu\n" "toggle_dev_sub_menu()\n" + _rebuild_menu_command,
        tooltip="切换开发菜单的显示状态。",
        icon=ui_res_lib.Icon.root_dev,
    )
    menu.add_menu_item(
        label=f"已安装版本: {str(package_version)}",
        enable=False,
        icon=ui_res_lib.Icon.misc_current_version,
    )
    # ------------------------------------ End ------------------------------------
    if PackagePrefs().is_skipping_menu_creation():
        print('GT-Tools: "Skip Menu Creation" preference is active. Menu creation was skipped.')
        unload_menu()
        return
    menu_path = menu.create_menu()
    return menu_path


if __name__ == "__main__":
    from pprint import pprint

    logger.setLevel(logging.DEBUG)
    out = None
    out = load_menu()
    pprint(out)
