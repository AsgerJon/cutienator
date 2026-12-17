"""
The namespace 'Qt' of Qt, a package of 'cutienator.QtCore': what Qt
writes inside it, under the names C++ has for it.

  from cutienator.QtCore import Qt
  Qt.Disambiguated_t

A class is brought in the first time it is asked for.

Qt's functions that belong to no class, as 'mightBeRichText', are
written by hand on 2026-12-16, each in a file of its own, and brought in
as a class is. The 24 put into a QTextStream, as 'endl', are in one file.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.PackageGenerator. Changes made here are
#  lost.
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'Disambiguated_t',
    'partial_ordering',
    'strong_ordering',
    'weak_ordering',
    'mightBeRichText',
    'convertFromPlainText',
    'beginPropertyUpdateGroup',
    'endPropertyUpdateGroup',
    'bin',
    'oct',
    'dec',
    'hex',
    'showbase',
    'forcesign',
    'forcepoint',
    'noshowbase',
    'noforcesign',
    'noforcepoint',
    'uppercasebase',
    'uppercasedigits',
    'lowercasebase',
    'lowercasedigits',
    'fixed',
    'scientific',
    'left',
    'right',
    'center',
    'endl',
    'flush',
    'reset',
    'bom',
    'ws',
    'codecForHtml',
    'AlignmentFlag',
    'Alignment',
    'AnchorPoint',
    'ApplicationAttribute',
    'ApplicationState',
    'ApplicationStates',
    'ArrowType',
    'AspectRatioMode',
    'Axis',
    'BGMode',
    'BrushStyle',
    'CaseSensitivity',
    'CheckState',
    'ChecksumType',
    'ClipOperation',
    'ColorScheme',
    'ConnectionType',
    'ContextMenuPolicy',
    'ContextMenuTrigger',
    'ContrastPreference',
    'CoordinateSystem',
    'Corner',
    'CursorMoveStyle',
    'CursorShape',
    'DateFormat',
    'DayOfWeek',
    'DockWidgetArea',
    'DockWidgetAreas',
    'DockWidgetAreaSizes',
    'DropAction',
    'DropActions',
    'Edge',
    'Edges',
    'EnterKeyType',
    'EventPriority',
    'FillRule',
    'FindChildOption',
    'FindChildOptions',
    'FocusPolicy',
    'FocusReason',
    'GestureFlag',
    'GestureFlags',
    'GestureState',
    'GestureType',
    'GlobalColor',
    'HighDpiScaleFactorRoundingPolicy',
    'HitTestAccuracy',
    'ImageConversionFlag',
    'ImageConversionFlags',
    'Initialization',
    'InputMethodHint',
    'InputMethodHints',
    'InputMethodQuery',
    'InputMethodQueries',
    'ItemDataRole',
    'ItemFlag',
    'ItemFlags',
    'ItemSelectionMode',
    'ItemSelectionOperation',
    'Key',
    'KeyboardModifier',
    'KeyboardModifiers',
    'LayoutDirection',
    'MaskMode',
    'MatchFlag',
    'MatchFlags',
    'Modifier',
    'Modifiers',
    'MotionPreference',
    'MouseButton',
    'MouseButtons',
    'MouseEventFlag',
    'MouseEventFlags',
    'MouseEventSource',
    'NativeGestureType',
    'NavigationMode',
    'Orientation',
    'Orientations',
    'PenCapStyle',
    'PenJoinStyle',
    'PenStyle',
    'PermissionStatus',
    'ReturnByValueConstant',
    'ScreenOrientation',
    'ScreenOrientations',
    'ScrollBarPolicy',
    'ScrollPhase',
    'ShortcutContext',
    'SizeHint',
    'SizeMode',
    'SortOrder',
    'SplitBehaviorFlags',
    'SplitBehavior',
    'TabFocusBehavior',
    'TextElideMode',
    'TextFlag',
    'TextFormat',
    'TextInteractionFlag',
    'TextInteractionFlags',
    'TileRule',
    'TimeSpec',
    'TimerId',
    'TimerType',
    'ToolBarArea',
    'ToolBarAreas',
    'ToolBarAreaSizes',
    'ToolButtonStyle',
    'TouchPointState',
    'TouchPointStates',
    'TransformationMode',
    'UIEffect',
    'WhiteSpaceMode',
    'WidgetAttribute',
    'WindowFrameSection',
    'WindowModality',
    'WindowState',
    'WindowStates',
    'WindowType',
    'WindowFlags',
    'AlignLeft',
    'AlignLeading',
    'AlignRight',
    'AlignTrailing',
    'AlignHCenter',
    'AlignJustify',
    'AlignAbsolute',
    'AlignHorizontal_Mask',
    'AlignTop',
    'AlignBottom',
    'AlignVCenter',
    'AlignBaseline',
    'AlignVertical_Mask',
    'AlignCenter',
    'AnchorLeft',
    'AnchorHorizontalCenter',
    'AnchorRight',
    'AnchorTop',
    'AnchorVerticalCenter',
    'AnchorBottom',
    'AA_QtQuickUseDefaultSizePolicy',
    'AA_DontShowIconsInMenus',
    'AA_NativeWindows',
    'AA_DontCreateNativeWidgetSiblings',
    'AA_PluginApplication',
    'AA_DontUseNativeMenuBar',
    'AA_MacDontSwapCtrlAndMeta',
    'AA_Use96Dpi',
    'AA_DisableNativeVirtualKeyboard',
    'AA_DontUseNativeMenuWindows',
    'AA_SynthesizeTouchForUnhandledMouseEvents',
    'AA_SynthesizeMouseForUnhandledTouchEvents',
    'AA_UseHighDpiPixmaps',
    'AA_ForceRasterWidgets',
    'AA_UseDesktopOpenGL',
    'AA_UseOpenGLES',
    'AA_UseSoftwareOpenGL',
    'AA_ShareOpenGLContexts',
    'AA_SetPalette',
    'AA_EnableHighDpiScaling',
    'AA_DisableHighDpiScaling',
    'AA_UseStyleSheetPropagationInWidgetStyles',
    'AA_DontUseNativeDialogs',
    'AA_SynthesizeMouseForUnhandledTabletEvents',
    'AA_CompressHighFrequencyEvents',
    'AA_DontCheckOpenGLContextThreadAffinity',
    'AA_DisableShaderDiskCache',
    'AA_DontShowShortcutsInContextMenus',
    'AA_CompressTabletEvents',
    'AA_DisableSessionManager',
    'AA_AttributeCount',
    'ApplicationSuspended',
    'ApplicationHidden',
    'ApplicationInactive',
    'ApplicationActive',
    'NoArrow',
    'UpArrow',
    'DownArrow',
    'LeftArrow',
    'RightArrow',
    'IgnoreAspectRatio',
    'KeepAspectRatio',
    'KeepAspectRatioByExpanding',
    'XAxis',
    'YAxis',
    'ZAxis',
    'TransparentMode',
    'OpaqueMode',
    'NoBrush',
    'SolidPattern',
    'Dense1Pattern',
    'Dense2Pattern',
    'Dense3Pattern',
    'Dense4Pattern',
    'Dense5Pattern',
    'Dense6Pattern',
    'Dense7Pattern',
    'HorPattern',
    'VerPattern',
    'CrossPattern',
    'BDiagPattern',
    'FDiagPattern',
    'DiagCrossPattern',
    'LinearGradientPattern',
    'RadialGradientPattern',
    'ConicalGradientPattern',
    'TexturePattern',
    'CaseInsensitive',
    'CaseSensitive',
    'Unchecked',
    'PartiallyChecked',
    'Checked',
    'ChecksumIso3309',
    'ChecksumItuV41',
    'NoClip',
    'ReplaceClip',
    'IntersectClip',
    'AutoConnection',
    'DirectConnection',
    'QueuedConnection',
    'BlockingQueuedConnection',
    'UniqueConnection',
    'SingleShotConnection',
    'NoContextMenu',
    'DefaultContextMenu',
    'ActionsContextMenu',
    'CustomContextMenu',
    'PreventContextMenu',
    'DeviceCoordinates',
    'LogicalCoordinates',
    'TopLeftCorner',
    'TopRightCorner',
    'BottomLeftCorner',
    'BottomRightCorner',
    'LogicalMoveStyle',
    'VisualMoveStyle',
    'ArrowCursor',
    'UpArrowCursor',
    'CrossCursor',
    'WaitCursor',
    'IBeamCursor',
    'SizeVerCursor',
    'SizeHorCursor',
    'SizeBDiagCursor',
    'SizeFDiagCursor',
    'SizeAllCursor',
    'BlankCursor',
    'SplitVCursor',
    'SplitHCursor',
    'PointingHandCursor',
    'ForbiddenCursor',
    'WhatsThisCursor',
    'BusyCursor',
    'OpenHandCursor',
    'ClosedHandCursor',
    'DragCopyCursor',
    'DragMoveCursor',
    'DragLinkCursor',
    'LastCursor',
    'BitmapCursor',
    'CustomCursor',
    'TextDate',
    'ISODate',
    'RFC2822Date',
    'ISODateWithMs',
    'Monday',
    'Tuesday',
    'Wednesday',
    'Thursday',
    'Friday',
    'Saturday',
    'Sunday',
    'LeftDockWidgetArea',
    'RightDockWidgetArea',
    'TopDockWidgetArea',
    'BottomDockWidgetArea',
    'DockWidgetArea_Mask',
    'AllDockWidgetAreas',
    'NoDockWidgetArea',
    'NDockWidgetAreas',
    'CopyAction',
    'MoveAction',
    'LinkAction',
    'ActionMask',
    'TargetMoveAction',
    'IgnoreAction',
    'TopEdge',
    'LeftEdge',
    'RightEdge',
    'BottomEdge',
    'EnterKeyDefault',
    'EnterKeyReturn',
    'EnterKeyDone',
    'EnterKeyGo',
    'EnterKeySend',
    'EnterKeySearch',
    'EnterKeyNext',
    'EnterKeyPrevious',
    'HighEventPriority',
    'NormalEventPriority',
    'LowEventPriority',
    'OddEvenFill',
    'WindingFill',
    'FindDirectChildrenOnly',
    'FindChildrenRecursively',
    'NoFocus',
    'TabFocus',
    'ClickFocus',
    'StrongFocus',
    'WheelFocus',
    'MouseFocusReason',
    'TabFocusReason',
    'BacktabFocusReason',
    'ActiveWindowFocusReason',
    'PopupFocusReason',
    'ShortcutFocusReason',
    'MenuBarFocusReason',
    'OtherFocusReason',
    'NoFocusReason',
    'DontStartGestureOnChildren',
    'ReceivePartialGestures',
    'IgnoredGesturesPropagateToParent',
    'NoGesture',
    'GestureStarted',
    'GestureUpdated',
    'GestureFinished',
    'GestureCanceled',
    'TapGesture',
    'TapAndHoldGesture',
    'PanGesture',
    'PinchGesture',
    'SwipeGesture',
    'CustomGesture',
    'LastGestureType',
    'color0',
    'color1',
    'black',
    'white',
    'darkGray',
    'gray',
    'lightGray',
    'red',
    'green',
    'blue',
    'cyan',
    'magenta',
    'yellow',
    'darkRed',
    'darkGreen',
    'darkBlue',
    'darkCyan',
    'darkMagenta',
    'darkYellow',
    'transparent',
    'ExactHit',
    'FuzzyHit',
    'ColorMode_Mask',
    'AutoColor',
    'ColorOnly',
    'MonoOnly',
    'AlphaDither_Mask',
    'ThresholdAlphaDither',
    'OrderedAlphaDither',
    'DiffuseAlphaDither',
    'NoAlpha',
    'Dither_Mask',
    'DiffuseDither',
    'OrderedDither',
    'ThresholdDither',
    'DitherMode_Mask',
    'AutoDither',
    'PreferDither',
    'AvoidDither',
    'NoOpaqueDetection',
    'NoFormatConversion',
    'ImhNone',
    'ImhHiddenText',
    'ImhSensitiveData',
    'ImhNoAutoUppercase',
    'ImhPreferNumbers',
    'ImhPreferUppercase',
    'ImhPreferLowercase',
    'ImhNoPredictiveText',
    'ImhDate',
    'ImhTime',
    'ImhPreferLatin',
    'ImhMultiLine',
    'ImhNoEditMenu',
    'ImhNoTextHandles',
    'ImhNoFullscreen',
    'ImhDigitsOnly',
    'ImhFormattedNumbersOnly',
    'ImhUppercaseOnly',
    'ImhLowercaseOnly',
    'ImhDialableCharactersOnly',
    'ImhEmailCharactersOnly',
    'ImhUrlCharactersOnly',
    'ImhLatinOnly',
    'ImhDecimalNumbersOnly',
    'ImhExclusiveInputMask',
    'ImEnabled',
    'ImCursorRectangle',
    'ImFont',
    'ImCursorPosition',
    'ImSurroundingText',
    'ImCurrentSelection',
    'ImMaximumTextLength',
    'ImAnchorPosition',
    'ImHints',
    'ImPreferredLanguage',
    'ImAbsolutePosition',
    'ImTextBeforeCursor',
    'ImTextAfterCursor',
    'ImEnterKeyType',
    'ImAnchorRectangle',
    'ImInputItemClipRectangle',
    'ImReadOnly',
    'ImPlatformData',
    'ImQueryInput',
    'ImQueryAll',
    'DisplayRole',
    'DecorationRole',
    'EditRole',
    'ToolTipRole',
    'StatusTipRole',
    'WhatsThisRole',
    'FontRole',
    'TextAlignmentRole',
    'BackgroundRole',
    'ForegroundRole',
    'CheckStateRole',
    'AccessibleTextRole',
    'AccessibleDescriptionRole',
    'SizeHintRole',
    'InitialSortOrderRole',
    'DisplayPropertyRole',
    'DecorationPropertyRole',
    'ToolTipPropertyRole',
    'StatusTipPropertyRole',
    'WhatsThisPropertyRole',
    'RangeModelDataRole',
    'RangeModelAdapterRole',
    'UserRole',
    'StandardItemFlagsRole',
    'FileInfoRole',
    'RemoteObjectsCacheRole',
    'NoItemFlags',
    'ItemIsSelectable',
    'ItemIsEditable',
    'ItemIsDragEnabled',
    'ItemIsDropEnabled',
    'ItemIsUserCheckable',
    'ItemIsEnabled',
    'ItemIsAutoTristate',
    'ItemNeverHasChildren',
    'ItemIsUserTristate',
    'ContainsItemShape',
    'IntersectsItemShape',
    'ContainsItemBoundingRect',
    'IntersectsItemBoundingRect',
    'ReplaceSelection',
    'AddToSelection',
    'Key_Space',
    'Key_Any',
    'Key_Exclam',
    'Key_QuoteDbl',
    'Key_NumberSign',
    'Key_Dollar',
    'Key_Percent',
    'Key_Ampersand',
    'Key_Apostrophe',
    'Key_ParenLeft',
    'Key_ParenRight',
    'Key_Asterisk',
    'Key_Plus',
    'Key_Comma',
    'Key_Minus',
    'Key_Period',
    'Key_Slash',
    'Key_0',
    'Key_1',
    'Key_2',
    'Key_3',
    'Key_4',
    'Key_5',
    'Key_6',
    'Key_7',
    'Key_8',
    'Key_9',
    'Key_Colon',
    'Key_Semicolon',
    'Key_Less',
    'Key_Equal',
    'Key_Greater',
    'Key_Question',
    'Key_At',
    'Key_A',
    'Key_B',
    'Key_C',
    'Key_D',
    'Key_E',
    'Key_F',
    'Key_G',
    'Key_H',
    'Key_I',
    'Key_J',
    'Key_K',
    'Key_L',
    'Key_M',
    'Key_N',
    'Key_O',
    'Key_P',
    'Key_Q',
    'Key_R',
    'Key_S',
    'Key_T',
    'Key_U',
    'Key_V',
    'Key_W',
    'Key_X',
    'Key_Y',
    'Key_Z',
    'Key_BracketLeft',
    'Key_Backslash',
    'Key_BracketRight',
    'Key_AsciiCircum',
    'Key_Underscore',
    'Key_QuoteLeft',
    'Key_BraceLeft',
    'Key_Bar',
    'Key_BraceRight',
    'Key_AsciiTilde',
    'Key_nobreakspace',
    'Key_exclamdown',
    'Key_cent',
    'Key_sterling',
    'Key_currency',
    'Key_yen',
    'Key_brokenbar',
    'Key_section',
    'Key_diaeresis',
    'Key_copyright',
    'Key_ordfeminine',
    'Key_guillemotleft',
    'Key_notsign',
    'Key_hyphen',
    'Key_registered',
    'Key_macron',
    'Key_degree',
    'Key_plusminus',
    'Key_twosuperior',
    'Key_threesuperior',
    'Key_acute',
    'Key_micro',
    'Key_mu',
    'Key_paragraph',
    'Key_periodcentered',
    'Key_cedilla',
    'Key_onesuperior',
    'Key_masculine',
    'Key_guillemotright',
    'Key_onequarter',
    'Key_onehalf',
    'Key_threequarters',
    'Key_questiondown',
    'Key_Agrave',
    'Key_Aacute',
    'Key_Acircumflex',
    'Key_Atilde',
    'Key_Adiaeresis',
    'Key_Aring',
    'Key_AE',
    'Key_Ccedilla',
    'Key_Egrave',
    'Key_Eacute',
    'Key_Ecircumflex',
    'Key_Ediaeresis',
    'Key_Igrave',
    'Key_Iacute',
    'Key_Icircumflex',
    'Key_Idiaeresis',
    'Key_ETH',
    'Key_Ntilde',
    'Key_Ograve',
    'Key_Oacute',
    'Key_Ocircumflex',
    'Key_Otilde',
    'Key_Odiaeresis',
    'Key_multiply',
    'Key_Ooblique',
    'Key_Ugrave',
    'Key_Uacute',
    'Key_Ucircumflex',
    'Key_Udiaeresis',
    'Key_Yacute',
    'Key_THORN',
    'Key_ssharp',
    'Key_division',
    'Key_ydiaeresis',
    'Key_Escape',
    'Key_Tab',
    'Key_Backtab',
    'Key_Backspace',
    'Key_Return',
    'Key_Enter',
    'Key_Insert',
    'Key_Delete',
    'Key_Pause',
    'Key_Print',
    'Key_SysReq',
    'Key_Clear',
    'Key_Home',
    'Key_End',
    'Key_Left',
    'Key_Up',
    'Key_Right',
    'Key_Down',
    'Key_PageUp',
    'Key_PageDown',
    'Key_Shift',
    'Key_Control',
    'Key_Meta',
    'Key_Alt',
    'Key_CapsLock',
    'Key_NumLock',
    'Key_ScrollLock',
    'Key_F1',
    'Key_F2',
    'Key_F3',
    'Key_F4',
    'Key_F5',
    'Key_F6',
    'Key_F7',
    'Key_F8',
    'Key_F9',
    'Key_F10',
    'Key_F11',
    'Key_F12',
    'Key_F13',
    'Key_F14',
    'Key_F15',
    'Key_F16',
    'Key_F17',
    'Key_F18',
    'Key_F19',
    'Key_F20',
    'Key_F21',
    'Key_F22',
    'Key_F23',
    'Key_F24',
    'Key_F25',
    'Key_F26',
    'Key_F27',
    'Key_F28',
    'Key_F29',
    'Key_F30',
    'Key_F31',
    'Key_F32',
    'Key_F33',
    'Key_F34',
    'Key_F35',
    'Key_Super_L',
    'Key_Super_R',
    'Key_Menu',
    'Key_Hyper_L',
    'Key_Hyper_R',
    'Key_Help',
    'Key_Direction_L',
    'Key_Direction_R',
    'Key_AltGr',
    'Key_Multi_key',
    'Key_Codeinput',
    'Key_SingleCandidate',
    'Key_MultipleCandidate',
    'Key_PreviousCandidate',
    'Key_Mode_switch',
    'Key_Kanji',
    'Key_Muhenkan',
    'Key_Henkan',
    'Key_Romaji',
    'Key_Hiragana',
    'Key_Katakana',
    'Key_Hiragana_Katakana',
    'Key_Zenkaku',
    'Key_Hankaku',
    'Key_Zenkaku_Hankaku',
    'Key_Touroku',
    'Key_Massyo',
    'Key_Kana_Lock',
    'Key_Kana_Shift',
    'Key_Eisu_Shift',
    'Key_Eisu_toggle',
    'Key_Hangul',
    'Key_Hangul_Start',
    'Key_Hangul_End',
    'Key_Hangul_Hanja',
    'Key_Hangul_Jamo',
    'Key_Hangul_Romaja',
    'Key_Hangul_Jeonja',
    'Key_Hangul_Banja',
    'Key_Hangul_PreHanja',
    'Key_Hangul_PostHanja',
    'Key_Hangul_Special',
    'Key_Dead_Grave',
    'Key_Dead_Acute',
    'Key_Dead_Circumflex',
    'Key_Dead_Tilde',
    'Key_Dead_Macron',
    'Key_Dead_Breve',
    'Key_Dead_Abovedot',
    'Key_Dead_Diaeresis',
    'Key_Dead_Abovering',
    'Key_Dead_Doubleacute',
    'Key_Dead_Caron',
    'Key_Dead_Cedilla',
    'Key_Dead_Ogonek',
    'Key_Dead_Iota',
    'Key_Dead_Voiced_Sound',
    'Key_Dead_Semivoiced_Sound',
    'Key_Dead_Belowdot',
    'Key_Dead_Hook',
    'Key_Dead_Horn',
    'Key_Dead_Stroke',
    'Key_Dead_Abovecomma',
    'Key_Dead_Abovereversedcomma',
    'Key_Dead_Doublegrave',
    'Key_Dead_Belowring',
    'Key_Dead_Belowmacron',
    'Key_Dead_Belowcircumflex',
    'Key_Dead_Belowtilde',
    'Key_Dead_Belowbreve',
    'Key_Dead_Belowdiaeresis',
    'Key_Dead_Invertedbreve',
    'Key_Dead_Belowcomma',
    'Key_Dead_Currency',
    'Key_Dead_a',
    'Key_Dead_A',
    'Key_Dead_e',
    'Key_Dead_E',
    'Key_Dead_i',
    'Key_Dead_I',
    'Key_Dead_o',
    'Key_Dead_O',
    'Key_Dead_u',
    'Key_Dead_U',
    'Key_Dead_Small_Schwa',
    'Key_Dead_Capital_Schwa',
    'Key_Dead_Greek',
    'Key_Dead_Lowline',
    'Key_Dead_Aboveverticalline',
    'Key_Dead_Belowverticalline',
    'Key_Dead_Longsolidusoverlay',
    'Key_Back',
    'Key_Forward',
    'Key_Stop',
    'Key_Refresh',
    'Key_VolumeDown',
    'Key_VolumeMute',
    'Key_VolumeUp',
    'Key_BassBoost',
    'Key_BassUp',
    'Key_BassDown',
    'Key_TrebleUp',
    'Key_TrebleDown',
    'Key_MediaPlay',
    'Key_MediaStop',
    'Key_MediaPrevious',
    'Key_MediaNext',
    'Key_MediaRecord',
    'Key_MediaPause',
    'Key_MediaTogglePlayPause',
    'Key_HomePage',
    'Key_Favorites',
    'Key_Search',
    'Key_Standby',
    'Key_OpenUrl',
    'Key_LaunchMail',
    'Key_LaunchMedia',
    'Key_Launch0',
    'Key_Launch1',
    'Key_Launch2',
    'Key_Launch3',
    'Key_Launch4',
    'Key_Launch5',
    'Key_Launch6',
    'Key_Launch7',
    'Key_Launch8',
    'Key_Launch9',
    'Key_LaunchA',
    'Key_LaunchB',
    'Key_LaunchC',
    'Key_LaunchD',
    'Key_LaunchE',
    'Key_LaunchF',
    'Key_MonBrightnessUp',
    'Key_MonBrightnessDown',
    'Key_KeyboardLightOnOff',
    'Key_KeyboardBrightnessUp',
    'Key_KeyboardBrightnessDown',
    'Key_PowerOff',
    'Key_WakeUp',
    'Key_Eject',
    'Key_ScreenSaver',
    'Key_WWW',
    'Key_Memo',
    'Key_LightBulb',
    'Key_Shop',
    'Key_History',
    'Key_AddFavorite',
    'Key_HotLinks',
    'Key_BrightnessAdjust',
    'Key_Finance',
    'Key_Community',
    'Key_AudioRewind',
    'Key_BackForward',
    'Key_ApplicationLeft',
    'Key_ApplicationRight',
    'Key_Book',
    'Key_CD',
    'Key_Calculator',
    'Key_ToDoList',
    'Key_ClearGrab',
    'Key_Close',
    'Key_Copy',
    'Key_Cut',
    'Key_Display',
    'Key_DOS',
    'Key_Documents',
    'Key_Excel',
    'Key_Explorer',
    'Key_Game',
    'Key_Go',
    'Key_iTouch',
    'Key_LogOff',
    'Key_Market',
    'Key_Meeting',
    'Key_MenuKB',
    'Key_MenuPB',
    'Key_MySites',
    'Key_News',
    'Key_OfficeHome',
    'Key_Option',
    'Key_Paste',
    'Key_Phone',
    'Key_Calendar',
    'Key_Reply',
    'Key_Reload',
    'Key_RotateWindows',
    'Key_RotationPB',
    'Key_RotationKB',
    'Key_Save',
    'Key_Send',
    'Key_Spell',
    'Key_SplitScreen',
    'Key_Support',
    'Key_TaskPane',
    'Key_Terminal',
    'Key_Tools',
    'Key_Travel',
    'Key_Video',
    'Key_Word',
    'Key_Xfer',
    'Key_ZoomIn',
    'Key_ZoomOut',
    'Key_Away',
    'Key_Messenger',
    'Key_WebCam',
    'Key_MailForward',
    'Key_Pictures',
    'Key_Music',
    'Key_Battery',
    'Key_Bluetooth',
    'Key_WLAN',
    'Key_UWB',
    'Key_AudioForward',
    'Key_AudioRepeat',
    'Key_AudioRandomPlay',
    'Key_Subtitle',
    'Key_AudioCycleTrack',
    'Key_Time',
    'Key_Hibernate',
    'Key_View',
    'Key_TopMenu',
    'Key_PowerDown',
    'Key_Suspend',
    'Key_ContrastAdjust',
    'Key_LaunchG',
    'Key_LaunchH',
    'Key_TouchpadToggle',
    'Key_TouchpadOn',
    'Key_TouchpadOff',
    'Key_MicMute',
    'Key_Red',
    'Key_Green',
    'Key_Yellow',
    'Key_Blue',
    'Key_ChannelUp',
    'Key_ChannelDown',
    'Key_Guide',
    'Key_Info',
    'Key_Settings',
    'Key_MicVolumeUp',
    'Key_MicVolumeDown',
    'Key_Keyboard',
    'Key_New',
    'Key_Open',
    'Key_Find',
    'Key_Undo',
    'Key_Redo',
    'Key_MediaLast',
    'Key_Select',
    'Key_Yes',
    'Key_No',
    'Key_Cancel',
    'Key_Printer',
    'Key_Execute',
    'Key_Sleep',
    'Key_Play',
    'Key_Zoom',
    'Key_Exit',
    'Key_Context1',
    'Key_Context2',
    'Key_Context3',
    'Key_Context4',
    'Key_Call',
    'Key_Hangup',
    'Key_Flip',
    'Key_ToggleCallHangup',
    'Key_VoiceDial',
    'Key_LastNumberRedial',
    'Key_Camera',
    'Key_CameraFocus',
    'Key_unknown',
    'NoModifier',
    'ShiftModifier',
    'ControlModifier',
    'AltModifier',
    'MetaModifier',
    'KeypadModifier',
    'GroupSwitchModifier',
    'KeyboardModifierMask',
    'LeftToRight',
    'RightToLeft',
    'LayoutDirectionAuto',
    'MaskInColor',
    'MaskOutColor',
    'MatchExactly',
    'MatchContains',
    'MatchStartsWith',
    'MatchEndsWith',
    'MatchRegularExpression',
    'MatchWildcard',
    'MatchFixedString',
    'MatchTypeMask',
    'MatchCaseSensitive',
    'MatchWrap',
    'MatchRecursive',
    'META',
    'SHIFT',
    'CTRL',
    'ALT',
    'MODIFIER_MASK',
    'NoButton',
    'LeftButton',
    'RightButton',
    'MiddleButton',
    'BackButton',
    'XButton1',
    'ExtraButton1',
    'ForwardButton',
    'XButton2',
    'ExtraButton2',
    'TaskButton',
    'ExtraButton3',
    'ExtraButton4',
    'ExtraButton5',
    'ExtraButton6',
    'ExtraButton7',
    'ExtraButton8',
    'ExtraButton9',
    'ExtraButton10',
    'ExtraButton11',
    'ExtraButton12',
    'ExtraButton13',
    'ExtraButton14',
    'ExtraButton15',
    'ExtraButton16',
    'ExtraButton17',
    'ExtraButton18',
    'ExtraButton19',
    'ExtraButton20',
    'ExtraButton21',
    'ExtraButton22',
    'ExtraButton23',
    'ExtraButton24',
    'AllButtons',
    'MaxMouseButton',
    'MouseButtonMask',
    'NoMouseEventFlag',
    'MouseEventCreatedDoubleClick',
    'MouseEventFlagMask',
    'MouseEventNotSynthesized',
    'MouseEventSynthesizedBySystem',
    'MouseEventSynthesizedByQt',
    'MouseEventSynthesizedByApplication',
    'BeginNativeGesture',
    'EndNativeGesture',
    'PanNativeGesture',
    'ZoomNativeGesture',
    'SmartZoomNativeGesture',
    'RotateNativeGesture',
    'SwipeNativeGesture',
    'NavigationModeNone',
    'NavigationModeKeypadTabOrder',
    'NavigationModeKeypadDirectional',
    'NavigationModeCursorAuto',
    'NavigationModeCursorForceVisible',
    'Horizontal',
    'Vertical',
    'FlatCap',
    'SquareCap',
    'RoundCap',
    'MPenCapStyle',
    'MiterJoin',
    'BevelJoin',
    'RoundJoin',
    'SvgMiterJoin',
    'MPenJoinStyle',
    'NoPen',
    'SolidLine',
    'DashLine',
    'DotLine',
    'DashDotLine',
    'DashDotDotLine',
    'CustomDashLine',
    'MPenStyle',
    'ReturnByValue',
    'PrimaryOrientation',
    'PortraitOrientation',
    'LandscapeOrientation',
    'InvertedPortraitOrientation',
    'InvertedLandscapeOrientation',
    'ScrollBarAsNeeded',
    'ScrollBarAlwaysOff',
    'ScrollBarAlwaysOn',
    'NoScrollPhase',
    'ScrollBegin',
    'ScrollUpdate',
    'ScrollEnd',
    'ScrollMomentum',
    'WidgetShortcut',
    'WindowShortcut',
    'ApplicationShortcut',
    'WidgetWithChildrenShortcut',
    'MinimumSize',
    'PreferredSize',
    'MaximumSize',
    'MinimumDescent',
    'NSizeHints',
    'AbsoluteSize',
    'RelativeSize',
    'AscendingOrder',
    'DescendingOrder',
    'KeepEmptyParts',
    'SkipEmptyParts',
    'NoTabFocus',
    'TabFocusTextControls',
    'TabFocusListControls',
    'TabFocusAllControls',
    'ElideLeft',
    'ElideRight',
    'ElideMiddle',
    'ElideNone',
    'TextSingleLine',
    'TextDontClip',
    'TextExpandTabs',
    'TextShowMnemonic',
    'TextWordWrap',
    'TextWrapAnywhere',
    'TextDontPrint',
    'TextIncludeTrailingSpaces',
    'TextHideMnemonic',
    'TextJustificationForced',
    'TextForceLeftToRight',
    'TextForceRightToLeft',
    'TextLongestVariant',
    'PlainText',
    'RichText',
    'AutoText',
    'MarkdownText',
    'NoTextInteraction',
    'TextSelectableByMouse',
    'TextSelectableByKeyboard',
    'LinksAccessibleByMouse',
    'LinksAccessibleByKeyboard',
    'TextEditable',
    'TextEditorInteraction',
    'TextBrowserInteraction',
    'StretchTile',
    'RepeatTile',
    'RoundTile',
    'LocalTime',
    'UTC',
    'OffsetFromUTC',
    'TimeZone',
    'PreciseTimer',
    'CoarseTimer',
    'VeryCoarseTimer',
    'LeftToolBarArea',
    'RightToolBarArea',
    'TopToolBarArea',
    'BottomToolBarArea',
    'ToolBarArea_Mask',
    'AllToolBarAreas',
    'NoToolBarArea',
    'NToolBarAreas',
    'ToolButtonIconOnly',
    'ToolButtonTextOnly',
    'ToolButtonTextBesideIcon',
    'ToolButtonTextUnderIcon',
    'ToolButtonFollowStyle',
    'TouchPointUnknownState',
    'TouchPointPressed',
    'TouchPointMoved',
    'TouchPointStationary',
    'TouchPointReleased',
    'FastTransformation',
    'SmoothTransformation',
    'UI_General',
    'UI_AnimateMenu',
    'UI_FadeMenu',
    'UI_AnimateCombo',
    'UI_AnimateTooltip',
    'UI_FadeTooltip',
    'UI_AnimateToolBox',
    'WhiteSpaceNormal',
    'WhiteSpacePre',
    'WhiteSpaceNoWrap',
    'WhiteSpaceModeUndefined',
    'WA_Disabled',
    'WA_UnderMouse',
    'WA_MouseTracking',
    'WA_OpaquePaintEvent',
    'WA_StaticContents',
    'WA_LaidOut',
    'WA_PaintOnScreen',
    'WA_NoSystemBackground',
    'WA_UpdatesDisabled',
    'WA_Mapped',
    'WA_InputMethodEnabled',
    'WA_WState_Visible',
    'WA_WState_Hidden',
    'WA_ForceDisabled',
    'WA_KeyCompression',
    'WA_PendingMoveEvent',
    'WA_PendingResizeEvent',
    'WA_SetPalette',
    'WA_SetFont',
    'WA_SetCursor',
    'WA_NoChildEventsFromChildren',
    'WA_WindowModified',
    'WA_Resized',
    'WA_Moved',
    'WA_PendingUpdate',
    'WA_InvalidSize',
    'WA_CustomWhatsThis',
    'WA_LayoutOnEntireRect',
    'WA_OutsideWSRange',
    'WA_GrabbedShortcut',
    'WA_TransparentForMouseEvents',
    'WA_PaintUnclipped',
    'WA_SetWindowIcon',
    'WA_NoMouseReplay',
    'WA_DeleteOnClose',
    'WA_RightToLeft',
    'WA_SetLayoutDirection',
    'WA_NoChildEventsForParent',
    'WA_ForceUpdatesDisabled',
    'WA_WState_Created',
    'WA_WState_CompressKeys',
    'WA_WState_InPaintEvent',
    'WA_WState_Reparented',
    'WA_WState_ConfigPending',
    'WA_WState_Polished',
    'WA_WState_OwnSizePolicy',
    'WA_WState_ExplicitShowHide',
    'WA_ShowModal',
    'WA_MouseNoMask',
    'WA_NoMousePropagation',
    'WA_Hover',
    'WA_InputMethodTransparent',
    'WA_QuitOnClose',
    'WA_KeyboardFocusChange',
    'WA_AcceptDrops',
    'WA_DropSiteRegistered',
    'WA_WindowPropagation',
    'WA_NoX11EventCompression',
    'WA_TintedBackground',
    'WA_X11OpenGLOverlay',
    'WA_AlwaysShowToolTips',
    'WA_MacOpaqueSizeGrip',
    'WA_SetStyle',
    'WA_SetLocale',
    'WA_MacShowFocusRect',
    'WA_MacNormalSize',
    'WA_MacSmallSize',
    'WA_MacMiniSize',
    'WA_LayoutUsesWidgetRect',
    'WA_StyledBackground',
    'WA_CanHostQMdiSubWindowTitleBar',
    'WA_MacAlwaysShowToolWindow',
    'WA_StyleSheet',
    'WA_ShowWithoutActivating',
    'WA_X11BypassTransientForHint',
    'WA_NativeWindow',
    'WA_DontCreateNativeAncestors',
    'WA_DontShowOnScreen',
    'WA_X11NetWmWindowTypeDesktop',
    'WA_X11NetWmWindowTypeDock',
    'WA_X11NetWmWindowTypeToolBar',
    'WA_X11NetWmWindowTypeMenu',
    'WA_X11NetWmWindowTypeUtility',
    'WA_X11NetWmWindowTypeSplash',
    'WA_X11NetWmWindowTypeDialog',
    'WA_X11NetWmWindowTypeDropDownMenu',
    'WA_X11NetWmWindowTypePopupMenu',
    'WA_X11NetWmWindowTypeToolTip',
    'WA_X11NetWmWindowTypeNotification',
    'WA_X11NetWmWindowTypeCombo',
    'WA_X11NetWmWindowTypeDND',
    'WA_SetWindowModality',
    'WA_WState_WindowOpacitySet',
    'WA_TranslucentBackground',
    'WA_AcceptTouchEvents',
    'WA_WState_AcceptedTouchBeginEvent',
    'WA_TouchPadAcceptSingleTouchEvents',
    'WA_X11DoNotAcceptFocus',
    'WA_AlwaysStackOnTop',
    'WA_TabletTracking',
    'WA_ContentsMarginsRespectsSafeArea',
    'WA_StyleSheetTarget',
    'WA_AttributeCount',
    'NoSection',
    'LeftSection',
    'TopLeftSection',
    'TopSection',
    'TopRightSection',
    'RightSection',
    'BottomRightSection',
    'BottomSection',
    'BottomLeftSection',
    'TitleBarArea',
    'NonModal',
    'WindowModal',
    'ApplicationModal',
    'WindowNoState',
    'WindowMinimized',
    'WindowMaximized',
    'WindowFullScreen',
    'WindowActive',
    'Widget',
    'Window',
    'Dialog',
    'Sheet',
    'Drawer',
    'Popup',
    'Tool',
    'ToolTip',
    'SplashScreen',
    'Desktop',
    'SubWindow',
    'ForeignWindow',
    'CoverWindow',
    'WindowType_Mask',
    'MSWindowsFixedSizeDialogHint',
    'MSWindowsOwnDC',
    'BypassWindowManagerHint',
    'X11BypassWindowManagerHint',
    'FramelessWindowHint',
    'WindowTitleHint',
    'WindowSystemMenuHint',
    'WindowMinimizeButtonHint',
    'WindowMaximizeButtonHint',
    'WindowMinMaxButtonsHint',
    'WindowContextHelpButtonHint',
    'WindowShadeButtonHint',
    'WindowStaysOnTopHint',
    'WindowTransparentForInput',
    'WindowOverridesSystemGestures',
    'WindowDoesNotAcceptFocus',
    'MaximizeUsingFullscreenGeometryHint',
    'ExpandedClientAreaHint',
    'NoTitleBarBackgroundHint',
    'CustomizeWindowHint',
    'WindowStaysOnBottomHint',
    'WindowCloseButtonHint',
    'MacWindowToolBarButtonHint',
    'BypassGraphicsProxyWidget',
    'NoDropShadowWindowHint',
    'WindowFullscreenButtonHint',
    'Uninitialized',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._disambiguated_t import Disambiguated_t
  from ._partial_ordering import partial_ordering
  from ._strong_ordering import strong_ordering
  from ._weak_ordering import weak_ordering
  from ._might_be_rich_text import mightBeRichText
  from ._convert_from_plain_text import convertFromPlainText
  from ._begin_property_update_group import beginPropertyUpdateGroup
  from ._end_property_update_group import endPropertyUpdateGroup
  from ._text_stream_functions import bin, oct, dec, hex, showbase
  from ._text_stream_functions import forcesign, forcepoint, noshowbase
  from ._text_stream_functions import noforcesign, noforcepoint
  from ._text_stream_functions import uppercasebase, uppercasedigits
  from ._text_stream_functions import lowercasebase, lowercasedigits, fixed
  from ._text_stream_functions import scientific, left, right, center, endl
  from ._text_stream_functions import flush, reset, bom, ws
  from ._codec_for_html import codecForHtml
  from ._alignment_flag import AlignmentFlag
  from ._alignment_flag import Alignment
  from ._anchor_point import AnchorPoint
  from ._application_attribute import ApplicationAttribute
  from ._application_state import ApplicationState
  from ._application_state import ApplicationStates
  from ._arrow_type import ArrowType
  from ._aspect_ratio_mode import AspectRatioMode
  from ._axis import Axis
  from ._b_g_mode import BGMode
  from ._brush_style import BrushStyle
  from ._case_sensitivity import CaseSensitivity
  from ._check_state import CheckState
  from ._checksum_type import ChecksumType
  from ._clip_operation import ClipOperation
  from ._color_scheme import ColorScheme
  from ._connection_type import ConnectionType
  from ._context_menu_policy import ContextMenuPolicy
  from ._context_menu_trigger import ContextMenuTrigger
  from ._contrast_preference import ContrastPreference
  from ._coordinate_system import CoordinateSystem
  from ._corner import Corner
  from ._cursor_move_style import CursorMoveStyle
  from ._cursor_shape import CursorShape
  from ._date_format import DateFormat
  from ._day_of_week import DayOfWeek
  from ._dock_widget_area import DockWidgetArea
  from ._dock_widget_area import DockWidgetAreas
  from ._dock_widget_area_sizes import DockWidgetAreaSizes
  from ._drop_action import DropAction
  from ._drop_action import DropActions
  from ._edge import Edge
  from ._edge import Edges
  from ._enter_key_type import EnterKeyType
  from ._event_priority import EventPriority
  from ._fill_rule import FillRule
  from ._find_child_option import FindChildOption
  from ._find_child_option import FindChildOptions
  from ._focus_policy import FocusPolicy
  from ._focus_reason import FocusReason
  from ._gesture_flag import GestureFlag
  from ._gesture_flag import GestureFlags
  from ._gesture_state import GestureState
  from ._gesture_type import GestureType
  from ._global_color import GlobalColor
  from ._high_dpi_scale_factor_rounding_policy import (
      HighDpiScaleFactorRoundingPolicy)
  from ._hit_test_accuracy import HitTestAccuracy
  from ._image_conversion_flag import ImageConversionFlag
  from ._image_conversion_flag import ImageConversionFlags
  from ._initialization import Initialization
  from ._input_method_hint import InputMethodHint
  from ._input_method_hint import InputMethodHints
  from ._input_method_query import InputMethodQuery
  from ._input_method_query import InputMethodQueries
  from ._item_data_role import ItemDataRole
  from ._item_flag import ItemFlag
  from ._item_flag import ItemFlags
  from ._item_selection_mode import ItemSelectionMode
  from ._item_selection_operation import ItemSelectionOperation
  from ._key import Key
  from ._keyboard_modifier import KeyboardModifier
  from ._keyboard_modifier import KeyboardModifiers
  from ._layout_direction import LayoutDirection
  from ._mask_mode import MaskMode
  from ._match_flag import MatchFlag
  from ._match_flag import MatchFlags
  from ._modifier import Modifier
  from ._modifier import Modifiers
  from ._motion_preference import MotionPreference
  from ._mouse_button import MouseButton
  from ._mouse_button import MouseButtons
  from ._mouse_event_flag import MouseEventFlag
  from ._mouse_event_flag import MouseEventFlags
  from ._mouse_event_source import MouseEventSource
  from ._native_gesture_type import NativeGestureType
  from ._navigation_mode import NavigationMode
  from ._orientation import Orientation
  from ._orientation import Orientations
  from ._pen_cap_style import PenCapStyle
  from ._pen_join_style import PenJoinStyle
  from ._pen_style import PenStyle
  from ._permission_status import PermissionStatus
  from ._return_by_value_constant import ReturnByValueConstant
  from ._screen_orientation import ScreenOrientation
  from ._screen_orientation import ScreenOrientations
  from ._scroll_bar_policy import ScrollBarPolicy
  from ._scroll_phase import ScrollPhase
  from ._shortcut_context import ShortcutContext
  from ._size_hint import SizeHint
  from ._size_mode import SizeMode
  from ._sort_order import SortOrder
  from ._split_behavior_flags import SplitBehaviorFlags
  from ._split_behavior_flags import SplitBehavior
  from ._tab_focus_behavior import TabFocusBehavior
  from ._text_elide_mode import TextElideMode
  from ._text_flag import TextFlag
  from ._text_format import TextFormat
  from ._text_interaction_flag import TextInteractionFlag
  from ._text_interaction_flag import TextInteractionFlags
  from ._tile_rule import TileRule
  from ._time_spec import TimeSpec
  from ._timer_id import TimerId
  from ._timer_type import TimerType
  from ._tool_bar_area import ToolBarArea
  from ._tool_bar_area import ToolBarAreas
  from ._tool_bar_area_sizes import ToolBarAreaSizes
  from ._tool_button_style import ToolButtonStyle
  from ._touch_point_state import TouchPointState
  from ._touch_point_state import TouchPointStates
  from ._transformation_mode import TransformationMode
  from ._u_i_effect import UIEffect
  from ._white_space_mode import WhiteSpaceMode
  from ._widget_attribute import WidgetAttribute
  from ._window_frame_section import WindowFrameSection
  from ._window_modality import WindowModality
  from ._window_state import WindowState
  from ._window_state import WindowStates
  from ._window_type import WindowType
  from ._window_type import WindowFlags

  AlignLeft = AlignmentFlag.AlignLeft
  AlignLeading = AlignmentFlag.AlignLeading
  AlignRight = AlignmentFlag.AlignRight
  AlignTrailing = AlignmentFlag.AlignTrailing
  AlignHCenter = AlignmentFlag.AlignHCenter
  AlignJustify = AlignmentFlag.AlignJustify
  AlignAbsolute = AlignmentFlag.AlignAbsolute
  AlignHorizontal_Mask = AlignmentFlag.AlignHorizontal_Mask
  AlignTop = AlignmentFlag.AlignTop
  AlignBottom = AlignmentFlag.AlignBottom
  AlignVCenter = AlignmentFlag.AlignVCenter
  AlignBaseline = AlignmentFlag.AlignBaseline
  AlignVertical_Mask = AlignmentFlag.AlignVertical_Mask
  AlignCenter = AlignmentFlag.AlignCenter
  AnchorLeft = AnchorPoint.AnchorLeft
  AnchorHorizontalCenter = AnchorPoint.AnchorHorizontalCenter
  AnchorRight = AnchorPoint.AnchorRight
  AnchorTop = AnchorPoint.AnchorTop
  AnchorVerticalCenter = AnchorPoint.AnchorVerticalCenter
  AnchorBottom = AnchorPoint.AnchorBottom
  AA_QtQuickUseDefaultSizePolicy = (
      ApplicationAttribute.AA_QtQuickUseDefaultSizePolicy)
  AA_DontShowIconsInMenus = ApplicationAttribute.AA_DontShowIconsInMenus
  AA_NativeWindows = ApplicationAttribute.AA_NativeWindows
  AA_DontCreateNativeWidgetSiblings = (
      ApplicationAttribute.AA_DontCreateNativeWidgetSiblings)
  AA_PluginApplication = ApplicationAttribute.AA_PluginApplication
  AA_DontUseNativeMenuBar = ApplicationAttribute.AA_DontUseNativeMenuBar
  AA_MacDontSwapCtrlAndMeta = ApplicationAttribute.AA_MacDontSwapCtrlAndMeta
  AA_Use96Dpi = ApplicationAttribute.AA_Use96Dpi
  AA_DisableNativeVirtualKeyboard = (
      ApplicationAttribute.AA_DisableNativeVirtualKeyboard)
  AA_DontUseNativeMenuWindows = (
      ApplicationAttribute.AA_DontUseNativeMenuWindows)
  AA_SynthesizeTouchForUnhandledMouseEvents = (
      ApplicationAttribute.AA_SynthesizeTouchForUnhandledMouseEvents)
  AA_SynthesizeMouseForUnhandledTouchEvents = (
      ApplicationAttribute.AA_SynthesizeMouseForUnhandledTouchEvents)
  AA_UseHighDpiPixmaps = ApplicationAttribute.AA_UseHighDpiPixmaps
  AA_ForceRasterWidgets = ApplicationAttribute.AA_ForceRasterWidgets
  AA_UseDesktopOpenGL = ApplicationAttribute.AA_UseDesktopOpenGL
  AA_UseOpenGLES = ApplicationAttribute.AA_UseOpenGLES
  AA_UseSoftwareOpenGL = ApplicationAttribute.AA_UseSoftwareOpenGL
  AA_ShareOpenGLContexts = ApplicationAttribute.AA_ShareOpenGLContexts
  AA_SetPalette = ApplicationAttribute.AA_SetPalette
  AA_EnableHighDpiScaling = ApplicationAttribute.AA_EnableHighDpiScaling
  AA_DisableHighDpiScaling = ApplicationAttribute.AA_DisableHighDpiScaling
  AA_UseStyleSheetPropagationInWidgetStyles = (
      ApplicationAttribute.AA_UseStyleSheetPropagationInWidgetStyles)
  AA_DontUseNativeDialogs = ApplicationAttribute.AA_DontUseNativeDialogs
  AA_SynthesizeMouseForUnhandledTabletEvents = (
      ApplicationAttribute.AA_SynthesizeMouseForUnhandledTabletEvents)
  AA_CompressHighFrequencyEvents = (
      ApplicationAttribute.AA_CompressHighFrequencyEvents)
  AA_DontCheckOpenGLContextThreadAffinity = (
      ApplicationAttribute.AA_DontCheckOpenGLContextThreadAffinity)
  AA_DisableShaderDiskCache = ApplicationAttribute.AA_DisableShaderDiskCache
  AA_DontShowShortcutsInContextMenus = (
      ApplicationAttribute.AA_DontShowShortcutsInContextMenus)
  AA_CompressTabletEvents = ApplicationAttribute.AA_CompressTabletEvents
  AA_DisableSessionManager = ApplicationAttribute.AA_DisableSessionManager
  AA_AttributeCount = ApplicationAttribute.AA_AttributeCount
  ApplicationSuspended = ApplicationState.ApplicationSuspended
  ApplicationHidden = ApplicationState.ApplicationHidden
  ApplicationInactive = ApplicationState.ApplicationInactive
  ApplicationActive = ApplicationState.ApplicationActive
  NoArrow = ArrowType.NoArrow
  UpArrow = ArrowType.UpArrow
  DownArrow = ArrowType.DownArrow
  LeftArrow = ArrowType.LeftArrow
  RightArrow = ArrowType.RightArrow
  IgnoreAspectRatio = AspectRatioMode.IgnoreAspectRatio
  KeepAspectRatio = AspectRatioMode.KeepAspectRatio
  KeepAspectRatioByExpanding = AspectRatioMode.KeepAspectRatioByExpanding
  XAxis = Axis.XAxis
  YAxis = Axis.YAxis
  ZAxis = Axis.ZAxis
  TransparentMode = BGMode.TransparentMode
  OpaqueMode = BGMode.OpaqueMode
  NoBrush = BrushStyle.NoBrush
  SolidPattern = BrushStyle.SolidPattern
  Dense1Pattern = BrushStyle.Dense1Pattern
  Dense2Pattern = BrushStyle.Dense2Pattern
  Dense3Pattern = BrushStyle.Dense3Pattern
  Dense4Pattern = BrushStyle.Dense4Pattern
  Dense5Pattern = BrushStyle.Dense5Pattern
  Dense6Pattern = BrushStyle.Dense6Pattern
  Dense7Pattern = BrushStyle.Dense7Pattern
  HorPattern = BrushStyle.HorPattern
  VerPattern = BrushStyle.VerPattern
  CrossPattern = BrushStyle.CrossPattern
  BDiagPattern = BrushStyle.BDiagPattern
  FDiagPattern = BrushStyle.FDiagPattern
  DiagCrossPattern = BrushStyle.DiagCrossPattern
  LinearGradientPattern = BrushStyle.LinearGradientPattern
  RadialGradientPattern = BrushStyle.RadialGradientPattern
  ConicalGradientPattern = BrushStyle.ConicalGradientPattern
  TexturePattern = BrushStyle.TexturePattern
  CaseInsensitive = CaseSensitivity.CaseInsensitive
  CaseSensitive = CaseSensitivity.CaseSensitive
  Unchecked = CheckState.Unchecked
  PartiallyChecked = CheckState.PartiallyChecked
  Checked = CheckState.Checked
  ChecksumIso3309 = ChecksumType.ChecksumIso3309
  ChecksumItuV41 = ChecksumType.ChecksumItuV41
  NoClip = ClipOperation.NoClip
  ReplaceClip = ClipOperation.ReplaceClip
  IntersectClip = ClipOperation.IntersectClip
  AutoConnection = ConnectionType.AutoConnection
  DirectConnection = ConnectionType.DirectConnection
  QueuedConnection = ConnectionType.QueuedConnection
  BlockingQueuedConnection = ConnectionType.BlockingQueuedConnection
  UniqueConnection = ConnectionType.UniqueConnection
  SingleShotConnection = ConnectionType.SingleShotConnection
  NoContextMenu = ContextMenuPolicy.NoContextMenu
  DefaultContextMenu = ContextMenuPolicy.DefaultContextMenu
  ActionsContextMenu = ContextMenuPolicy.ActionsContextMenu
  CustomContextMenu = ContextMenuPolicy.CustomContextMenu
  PreventContextMenu = ContextMenuPolicy.PreventContextMenu
  DeviceCoordinates = CoordinateSystem.DeviceCoordinates
  LogicalCoordinates = CoordinateSystem.LogicalCoordinates
  TopLeftCorner = Corner.TopLeftCorner
  TopRightCorner = Corner.TopRightCorner
  BottomLeftCorner = Corner.BottomLeftCorner
  BottomRightCorner = Corner.BottomRightCorner
  LogicalMoveStyle = CursorMoveStyle.LogicalMoveStyle
  VisualMoveStyle = CursorMoveStyle.VisualMoveStyle
  ArrowCursor = CursorShape.ArrowCursor
  UpArrowCursor = CursorShape.UpArrowCursor
  CrossCursor = CursorShape.CrossCursor
  WaitCursor = CursorShape.WaitCursor
  IBeamCursor = CursorShape.IBeamCursor
  SizeVerCursor = CursorShape.SizeVerCursor
  SizeHorCursor = CursorShape.SizeHorCursor
  SizeBDiagCursor = CursorShape.SizeBDiagCursor
  SizeFDiagCursor = CursorShape.SizeFDiagCursor
  SizeAllCursor = CursorShape.SizeAllCursor
  BlankCursor = CursorShape.BlankCursor
  SplitVCursor = CursorShape.SplitVCursor
  SplitHCursor = CursorShape.SplitHCursor
  PointingHandCursor = CursorShape.PointingHandCursor
  ForbiddenCursor = CursorShape.ForbiddenCursor
  WhatsThisCursor = CursorShape.WhatsThisCursor
  BusyCursor = CursorShape.BusyCursor
  OpenHandCursor = CursorShape.OpenHandCursor
  ClosedHandCursor = CursorShape.ClosedHandCursor
  DragCopyCursor = CursorShape.DragCopyCursor
  DragMoveCursor = CursorShape.DragMoveCursor
  DragLinkCursor = CursorShape.DragLinkCursor
  LastCursor = CursorShape.LastCursor
  BitmapCursor = CursorShape.BitmapCursor
  CustomCursor = CursorShape.CustomCursor
  TextDate = DateFormat.TextDate
  ISODate = DateFormat.ISODate
  RFC2822Date = DateFormat.RFC2822Date
  ISODateWithMs = DateFormat.ISODateWithMs
  Monday = DayOfWeek.Monday
  Tuesday = DayOfWeek.Tuesday
  Wednesday = DayOfWeek.Wednesday
  Thursday = DayOfWeek.Thursday
  Friday = DayOfWeek.Friday
  Saturday = DayOfWeek.Saturday
  Sunday = DayOfWeek.Sunday
  LeftDockWidgetArea = DockWidgetArea.LeftDockWidgetArea
  RightDockWidgetArea = DockWidgetArea.RightDockWidgetArea
  TopDockWidgetArea = DockWidgetArea.TopDockWidgetArea
  BottomDockWidgetArea = DockWidgetArea.BottomDockWidgetArea
  DockWidgetArea_Mask = DockWidgetArea.DockWidgetArea_Mask
  AllDockWidgetAreas = DockWidgetArea.AllDockWidgetAreas
  NoDockWidgetArea = DockWidgetArea.NoDockWidgetArea
  NDockWidgetAreas = DockWidgetAreaSizes.NDockWidgetAreas
  CopyAction = DropAction.CopyAction
  MoveAction = DropAction.MoveAction
  LinkAction = DropAction.LinkAction
  ActionMask = DropAction.ActionMask
  TargetMoveAction = DropAction.TargetMoveAction
  IgnoreAction = DropAction.IgnoreAction
  TopEdge = Edge.TopEdge
  LeftEdge = Edge.LeftEdge
  RightEdge = Edge.RightEdge
  BottomEdge = Edge.BottomEdge
  EnterKeyDefault = EnterKeyType.EnterKeyDefault
  EnterKeyReturn = EnterKeyType.EnterKeyReturn
  EnterKeyDone = EnterKeyType.EnterKeyDone
  EnterKeyGo = EnterKeyType.EnterKeyGo
  EnterKeySend = EnterKeyType.EnterKeySend
  EnterKeySearch = EnterKeyType.EnterKeySearch
  EnterKeyNext = EnterKeyType.EnterKeyNext
  EnterKeyPrevious = EnterKeyType.EnterKeyPrevious
  HighEventPriority = EventPriority.HighEventPriority
  NormalEventPriority = EventPriority.NormalEventPriority
  LowEventPriority = EventPriority.LowEventPriority
  OddEvenFill = FillRule.OddEvenFill
  WindingFill = FillRule.WindingFill
  FindDirectChildrenOnly = FindChildOption.FindDirectChildrenOnly
  FindChildrenRecursively = FindChildOption.FindChildrenRecursively
  NoFocus = FocusPolicy.NoFocus
  TabFocus = FocusPolicy.TabFocus
  ClickFocus = FocusPolicy.ClickFocus
  StrongFocus = FocusPolicy.StrongFocus
  WheelFocus = FocusPolicy.WheelFocus
  MouseFocusReason = FocusReason.MouseFocusReason
  TabFocusReason = FocusReason.TabFocusReason
  BacktabFocusReason = FocusReason.BacktabFocusReason
  ActiveWindowFocusReason = FocusReason.ActiveWindowFocusReason
  PopupFocusReason = FocusReason.PopupFocusReason
  ShortcutFocusReason = FocusReason.ShortcutFocusReason
  MenuBarFocusReason = FocusReason.MenuBarFocusReason
  OtherFocusReason = FocusReason.OtherFocusReason
  NoFocusReason = FocusReason.NoFocusReason
  DontStartGestureOnChildren = GestureFlag.DontStartGestureOnChildren
  ReceivePartialGestures = GestureFlag.ReceivePartialGestures
  IgnoredGesturesPropagateToParent = (
      GestureFlag.IgnoredGesturesPropagateToParent)
  NoGesture = GestureState.NoGesture
  GestureStarted = GestureState.GestureStarted
  GestureUpdated = GestureState.GestureUpdated
  GestureFinished = GestureState.GestureFinished
  GestureCanceled = GestureState.GestureCanceled
  TapGesture = GestureType.TapGesture
  TapAndHoldGesture = GestureType.TapAndHoldGesture
  PanGesture = GestureType.PanGesture
  PinchGesture = GestureType.PinchGesture
  SwipeGesture = GestureType.SwipeGesture
  CustomGesture = GestureType.CustomGesture
  LastGestureType = GestureType.LastGestureType
  color0 = GlobalColor.color0
  color1 = GlobalColor.color1
  black = GlobalColor.black
  white = GlobalColor.white
  darkGray = GlobalColor.darkGray
  gray = GlobalColor.gray
  lightGray = GlobalColor.lightGray
  red = GlobalColor.red
  green = GlobalColor.green
  blue = GlobalColor.blue
  cyan = GlobalColor.cyan
  magenta = GlobalColor.magenta
  yellow = GlobalColor.yellow
  darkRed = GlobalColor.darkRed
  darkGreen = GlobalColor.darkGreen
  darkBlue = GlobalColor.darkBlue
  darkCyan = GlobalColor.darkCyan
  darkMagenta = GlobalColor.darkMagenta
  darkYellow = GlobalColor.darkYellow
  transparent = GlobalColor.transparent
  ExactHit = HitTestAccuracy.ExactHit
  FuzzyHit = HitTestAccuracy.FuzzyHit
  ColorMode_Mask = ImageConversionFlag.ColorMode_Mask
  AutoColor = ImageConversionFlag.AutoColor
  ColorOnly = ImageConversionFlag.ColorOnly
  MonoOnly = ImageConversionFlag.MonoOnly
  AlphaDither_Mask = ImageConversionFlag.AlphaDither_Mask
  ThresholdAlphaDither = ImageConversionFlag.ThresholdAlphaDither
  OrderedAlphaDither = ImageConversionFlag.OrderedAlphaDither
  DiffuseAlphaDither = ImageConversionFlag.DiffuseAlphaDither
  NoAlpha = ImageConversionFlag.NoAlpha
  Dither_Mask = ImageConversionFlag.Dither_Mask
  DiffuseDither = ImageConversionFlag.DiffuseDither
  OrderedDither = ImageConversionFlag.OrderedDither
  ThresholdDither = ImageConversionFlag.ThresholdDither
  DitherMode_Mask = ImageConversionFlag.DitherMode_Mask
  AutoDither = ImageConversionFlag.AutoDither
  PreferDither = ImageConversionFlag.PreferDither
  AvoidDither = ImageConversionFlag.AvoidDither
  NoOpaqueDetection = ImageConversionFlag.NoOpaqueDetection
  NoFormatConversion = ImageConversionFlag.NoFormatConversion
  ImhNone = InputMethodHint.ImhNone
  ImhHiddenText = InputMethodHint.ImhHiddenText
  ImhSensitiveData = InputMethodHint.ImhSensitiveData
  ImhNoAutoUppercase = InputMethodHint.ImhNoAutoUppercase
  ImhPreferNumbers = InputMethodHint.ImhPreferNumbers
  ImhPreferUppercase = InputMethodHint.ImhPreferUppercase
  ImhPreferLowercase = InputMethodHint.ImhPreferLowercase
  ImhNoPredictiveText = InputMethodHint.ImhNoPredictiveText
  ImhDate = InputMethodHint.ImhDate
  ImhTime = InputMethodHint.ImhTime
  ImhPreferLatin = InputMethodHint.ImhPreferLatin
  ImhMultiLine = InputMethodHint.ImhMultiLine
  ImhNoEditMenu = InputMethodHint.ImhNoEditMenu
  ImhNoTextHandles = InputMethodHint.ImhNoTextHandles
  ImhNoFullscreen = InputMethodHint.ImhNoFullscreen
  ImhDigitsOnly = InputMethodHint.ImhDigitsOnly
  ImhFormattedNumbersOnly = InputMethodHint.ImhFormattedNumbersOnly
  ImhUppercaseOnly = InputMethodHint.ImhUppercaseOnly
  ImhLowercaseOnly = InputMethodHint.ImhLowercaseOnly
  ImhDialableCharactersOnly = InputMethodHint.ImhDialableCharactersOnly
  ImhEmailCharactersOnly = InputMethodHint.ImhEmailCharactersOnly
  ImhUrlCharactersOnly = InputMethodHint.ImhUrlCharactersOnly
  ImhLatinOnly = InputMethodHint.ImhLatinOnly
  ImhDecimalNumbersOnly = InputMethodHint.ImhDecimalNumbersOnly
  ImhExclusiveInputMask = InputMethodHint.ImhExclusiveInputMask
  ImEnabled = InputMethodQuery.ImEnabled
  ImCursorRectangle = InputMethodQuery.ImCursorRectangle
  ImFont = InputMethodQuery.ImFont
  ImCursorPosition = InputMethodQuery.ImCursorPosition
  ImSurroundingText = InputMethodQuery.ImSurroundingText
  ImCurrentSelection = InputMethodQuery.ImCurrentSelection
  ImMaximumTextLength = InputMethodQuery.ImMaximumTextLength
  ImAnchorPosition = InputMethodQuery.ImAnchorPosition
  ImHints = InputMethodQuery.ImHints
  ImPreferredLanguage = InputMethodQuery.ImPreferredLanguage
  ImAbsolutePosition = InputMethodQuery.ImAbsolutePosition
  ImTextBeforeCursor = InputMethodQuery.ImTextBeforeCursor
  ImTextAfterCursor = InputMethodQuery.ImTextAfterCursor
  ImEnterKeyType = InputMethodQuery.ImEnterKeyType
  ImAnchorRectangle = InputMethodQuery.ImAnchorRectangle
  ImInputItemClipRectangle = InputMethodQuery.ImInputItemClipRectangle
  ImReadOnly = InputMethodQuery.ImReadOnly
  ImPlatformData = InputMethodQuery.ImPlatformData
  ImQueryInput = InputMethodQuery.ImQueryInput
  ImQueryAll = InputMethodQuery.ImQueryAll
  DisplayRole = ItemDataRole.DisplayRole
  DecorationRole = ItemDataRole.DecorationRole
  EditRole = ItemDataRole.EditRole
  ToolTipRole = ItemDataRole.ToolTipRole
  StatusTipRole = ItemDataRole.StatusTipRole
  WhatsThisRole = ItemDataRole.WhatsThisRole
  FontRole = ItemDataRole.FontRole
  TextAlignmentRole = ItemDataRole.TextAlignmentRole
  BackgroundRole = ItemDataRole.BackgroundRole
  ForegroundRole = ItemDataRole.ForegroundRole
  CheckStateRole = ItemDataRole.CheckStateRole
  AccessibleTextRole = ItemDataRole.AccessibleTextRole
  AccessibleDescriptionRole = ItemDataRole.AccessibleDescriptionRole
  SizeHintRole = ItemDataRole.SizeHintRole
  InitialSortOrderRole = ItemDataRole.InitialSortOrderRole
  DisplayPropertyRole = ItemDataRole.DisplayPropertyRole
  DecorationPropertyRole = ItemDataRole.DecorationPropertyRole
  ToolTipPropertyRole = ItemDataRole.ToolTipPropertyRole
  StatusTipPropertyRole = ItemDataRole.StatusTipPropertyRole
  WhatsThisPropertyRole = ItemDataRole.WhatsThisPropertyRole
  RangeModelDataRole = ItemDataRole.RangeModelDataRole
  RangeModelAdapterRole = ItemDataRole.RangeModelAdapterRole
  UserRole = ItemDataRole.UserRole
  StandardItemFlagsRole = ItemDataRole.StandardItemFlagsRole
  FileInfoRole = ItemDataRole.FileInfoRole
  RemoteObjectsCacheRole = ItemDataRole.RemoteObjectsCacheRole
  NoItemFlags = ItemFlag.NoItemFlags
  ItemIsSelectable = ItemFlag.ItemIsSelectable
  ItemIsEditable = ItemFlag.ItemIsEditable
  ItemIsDragEnabled = ItemFlag.ItemIsDragEnabled
  ItemIsDropEnabled = ItemFlag.ItemIsDropEnabled
  ItemIsUserCheckable = ItemFlag.ItemIsUserCheckable
  ItemIsEnabled = ItemFlag.ItemIsEnabled
  ItemIsAutoTristate = ItemFlag.ItemIsAutoTristate
  ItemNeverHasChildren = ItemFlag.ItemNeverHasChildren
  ItemIsUserTristate = ItemFlag.ItemIsUserTristate
  ContainsItemShape = ItemSelectionMode.ContainsItemShape
  IntersectsItemShape = ItemSelectionMode.IntersectsItemShape
  ContainsItemBoundingRect = ItemSelectionMode.ContainsItemBoundingRect
  IntersectsItemBoundingRect = ItemSelectionMode.IntersectsItemBoundingRect
  ReplaceSelection = ItemSelectionOperation.ReplaceSelection
  AddToSelection = ItemSelectionOperation.AddToSelection
  Key_Space = Key.Key_Space
  Key_Any = Key.Key_Any
  Key_Exclam = Key.Key_Exclam
  Key_QuoteDbl = Key.Key_QuoteDbl
  Key_NumberSign = Key.Key_NumberSign
  Key_Dollar = Key.Key_Dollar
  Key_Percent = Key.Key_Percent
  Key_Ampersand = Key.Key_Ampersand
  Key_Apostrophe = Key.Key_Apostrophe
  Key_ParenLeft = Key.Key_ParenLeft
  Key_ParenRight = Key.Key_ParenRight
  Key_Asterisk = Key.Key_Asterisk
  Key_Plus = Key.Key_Plus
  Key_Comma = Key.Key_Comma
  Key_Minus = Key.Key_Minus
  Key_Period = Key.Key_Period
  Key_Slash = Key.Key_Slash
  Key_0 = Key.Key_0
  Key_1 = Key.Key_1
  Key_2 = Key.Key_2
  Key_3 = Key.Key_3
  Key_4 = Key.Key_4
  Key_5 = Key.Key_5
  Key_6 = Key.Key_6
  Key_7 = Key.Key_7
  Key_8 = Key.Key_8
  Key_9 = Key.Key_9
  Key_Colon = Key.Key_Colon
  Key_Semicolon = Key.Key_Semicolon
  Key_Less = Key.Key_Less
  Key_Equal = Key.Key_Equal
  Key_Greater = Key.Key_Greater
  Key_Question = Key.Key_Question
  Key_At = Key.Key_At
  Key_A = Key.Key_A
  Key_B = Key.Key_B
  Key_C = Key.Key_C
  Key_D = Key.Key_D
  Key_E = Key.Key_E
  Key_F = Key.Key_F
  Key_G = Key.Key_G
  Key_H = Key.Key_H
  Key_I = Key.Key_I
  Key_J = Key.Key_J
  Key_K = Key.Key_K
  Key_L = Key.Key_L
  Key_M = Key.Key_M
  Key_N = Key.Key_N
  Key_O = Key.Key_O
  Key_P = Key.Key_P
  Key_Q = Key.Key_Q
  Key_R = Key.Key_R
  Key_S = Key.Key_S
  Key_T = Key.Key_T
  Key_U = Key.Key_U
  Key_V = Key.Key_V
  Key_W = Key.Key_W
  Key_X = Key.Key_X
  Key_Y = Key.Key_Y
  Key_Z = Key.Key_Z
  Key_BracketLeft = Key.Key_BracketLeft
  Key_Backslash = Key.Key_Backslash
  Key_BracketRight = Key.Key_BracketRight
  Key_AsciiCircum = Key.Key_AsciiCircum
  Key_Underscore = Key.Key_Underscore
  Key_QuoteLeft = Key.Key_QuoteLeft
  Key_BraceLeft = Key.Key_BraceLeft
  Key_Bar = Key.Key_Bar
  Key_BraceRight = Key.Key_BraceRight
  Key_AsciiTilde = Key.Key_AsciiTilde
  Key_nobreakspace = Key.Key_nobreakspace
  Key_exclamdown = Key.Key_exclamdown
  Key_cent = Key.Key_cent
  Key_sterling = Key.Key_sterling
  Key_currency = Key.Key_currency
  Key_yen = Key.Key_yen
  Key_brokenbar = Key.Key_brokenbar
  Key_section = Key.Key_section
  Key_diaeresis = Key.Key_diaeresis
  Key_copyright = Key.Key_copyright
  Key_ordfeminine = Key.Key_ordfeminine
  Key_guillemotleft = Key.Key_guillemotleft
  Key_notsign = Key.Key_notsign
  Key_hyphen = Key.Key_hyphen
  Key_registered = Key.Key_registered
  Key_macron = Key.Key_macron
  Key_degree = Key.Key_degree
  Key_plusminus = Key.Key_plusminus
  Key_twosuperior = Key.Key_twosuperior
  Key_threesuperior = Key.Key_threesuperior
  Key_acute = Key.Key_acute
  Key_micro = Key.Key_micro
  Key_mu = Key.Key_mu
  Key_paragraph = Key.Key_paragraph
  Key_periodcentered = Key.Key_periodcentered
  Key_cedilla = Key.Key_cedilla
  Key_onesuperior = Key.Key_onesuperior
  Key_masculine = Key.Key_masculine
  Key_guillemotright = Key.Key_guillemotright
  Key_onequarter = Key.Key_onequarter
  Key_onehalf = Key.Key_onehalf
  Key_threequarters = Key.Key_threequarters
  Key_questiondown = Key.Key_questiondown
  Key_Agrave = Key.Key_Agrave
  Key_Aacute = Key.Key_Aacute
  Key_Acircumflex = Key.Key_Acircumflex
  Key_Atilde = Key.Key_Atilde
  Key_Adiaeresis = Key.Key_Adiaeresis
  Key_Aring = Key.Key_Aring
  Key_AE = Key.Key_AE
  Key_Ccedilla = Key.Key_Ccedilla
  Key_Egrave = Key.Key_Egrave
  Key_Eacute = Key.Key_Eacute
  Key_Ecircumflex = Key.Key_Ecircumflex
  Key_Ediaeresis = Key.Key_Ediaeresis
  Key_Igrave = Key.Key_Igrave
  Key_Iacute = Key.Key_Iacute
  Key_Icircumflex = Key.Key_Icircumflex
  Key_Idiaeresis = Key.Key_Idiaeresis
  Key_ETH = Key.Key_ETH
  Key_Ntilde = Key.Key_Ntilde
  Key_Ograve = Key.Key_Ograve
  Key_Oacute = Key.Key_Oacute
  Key_Ocircumflex = Key.Key_Ocircumflex
  Key_Otilde = Key.Key_Otilde
  Key_Odiaeresis = Key.Key_Odiaeresis
  Key_multiply = Key.Key_multiply
  Key_Ooblique = Key.Key_Ooblique
  Key_Ugrave = Key.Key_Ugrave
  Key_Uacute = Key.Key_Uacute
  Key_Ucircumflex = Key.Key_Ucircumflex
  Key_Udiaeresis = Key.Key_Udiaeresis
  Key_Yacute = Key.Key_Yacute
  Key_THORN = Key.Key_THORN
  Key_ssharp = Key.Key_ssharp
  Key_division = Key.Key_division
  Key_ydiaeresis = Key.Key_ydiaeresis
  Key_Escape = Key.Key_Escape
  Key_Tab = Key.Key_Tab
  Key_Backtab = Key.Key_Backtab
  Key_Backspace = Key.Key_Backspace
  Key_Return = Key.Key_Return
  Key_Enter = Key.Key_Enter
  Key_Insert = Key.Key_Insert
  Key_Delete = Key.Key_Delete
  Key_Pause = Key.Key_Pause
  Key_Print = Key.Key_Print
  Key_SysReq = Key.Key_SysReq
  Key_Clear = Key.Key_Clear
  Key_Home = Key.Key_Home
  Key_End = Key.Key_End
  Key_Left = Key.Key_Left
  Key_Up = Key.Key_Up
  Key_Right = Key.Key_Right
  Key_Down = Key.Key_Down
  Key_PageUp = Key.Key_PageUp
  Key_PageDown = Key.Key_PageDown
  Key_Shift = Key.Key_Shift
  Key_Control = Key.Key_Control
  Key_Meta = Key.Key_Meta
  Key_Alt = Key.Key_Alt
  Key_CapsLock = Key.Key_CapsLock
  Key_NumLock = Key.Key_NumLock
  Key_ScrollLock = Key.Key_ScrollLock
  Key_F1 = Key.Key_F1
  Key_F2 = Key.Key_F2
  Key_F3 = Key.Key_F3
  Key_F4 = Key.Key_F4
  Key_F5 = Key.Key_F5
  Key_F6 = Key.Key_F6
  Key_F7 = Key.Key_F7
  Key_F8 = Key.Key_F8
  Key_F9 = Key.Key_F9
  Key_F10 = Key.Key_F10
  Key_F11 = Key.Key_F11
  Key_F12 = Key.Key_F12
  Key_F13 = Key.Key_F13
  Key_F14 = Key.Key_F14
  Key_F15 = Key.Key_F15
  Key_F16 = Key.Key_F16
  Key_F17 = Key.Key_F17
  Key_F18 = Key.Key_F18
  Key_F19 = Key.Key_F19
  Key_F20 = Key.Key_F20
  Key_F21 = Key.Key_F21
  Key_F22 = Key.Key_F22
  Key_F23 = Key.Key_F23
  Key_F24 = Key.Key_F24
  Key_F25 = Key.Key_F25
  Key_F26 = Key.Key_F26
  Key_F27 = Key.Key_F27
  Key_F28 = Key.Key_F28
  Key_F29 = Key.Key_F29
  Key_F30 = Key.Key_F30
  Key_F31 = Key.Key_F31
  Key_F32 = Key.Key_F32
  Key_F33 = Key.Key_F33
  Key_F34 = Key.Key_F34
  Key_F35 = Key.Key_F35
  Key_Super_L = Key.Key_Super_L
  Key_Super_R = Key.Key_Super_R
  Key_Menu = Key.Key_Menu
  Key_Hyper_L = Key.Key_Hyper_L
  Key_Hyper_R = Key.Key_Hyper_R
  Key_Help = Key.Key_Help
  Key_Direction_L = Key.Key_Direction_L
  Key_Direction_R = Key.Key_Direction_R
  Key_AltGr = Key.Key_AltGr
  Key_Multi_key = Key.Key_Multi_key
  Key_Codeinput = Key.Key_Codeinput
  Key_SingleCandidate = Key.Key_SingleCandidate
  Key_MultipleCandidate = Key.Key_MultipleCandidate
  Key_PreviousCandidate = Key.Key_PreviousCandidate
  Key_Mode_switch = Key.Key_Mode_switch
  Key_Kanji = Key.Key_Kanji
  Key_Muhenkan = Key.Key_Muhenkan
  Key_Henkan = Key.Key_Henkan
  Key_Romaji = Key.Key_Romaji
  Key_Hiragana = Key.Key_Hiragana
  Key_Katakana = Key.Key_Katakana
  Key_Hiragana_Katakana = Key.Key_Hiragana_Katakana
  Key_Zenkaku = Key.Key_Zenkaku
  Key_Hankaku = Key.Key_Hankaku
  Key_Zenkaku_Hankaku = Key.Key_Zenkaku_Hankaku
  Key_Touroku = Key.Key_Touroku
  Key_Massyo = Key.Key_Massyo
  Key_Kana_Lock = Key.Key_Kana_Lock
  Key_Kana_Shift = Key.Key_Kana_Shift
  Key_Eisu_Shift = Key.Key_Eisu_Shift
  Key_Eisu_toggle = Key.Key_Eisu_toggle
  Key_Hangul = Key.Key_Hangul
  Key_Hangul_Start = Key.Key_Hangul_Start
  Key_Hangul_End = Key.Key_Hangul_End
  Key_Hangul_Hanja = Key.Key_Hangul_Hanja
  Key_Hangul_Jamo = Key.Key_Hangul_Jamo
  Key_Hangul_Romaja = Key.Key_Hangul_Romaja
  Key_Hangul_Jeonja = Key.Key_Hangul_Jeonja
  Key_Hangul_Banja = Key.Key_Hangul_Banja
  Key_Hangul_PreHanja = Key.Key_Hangul_PreHanja
  Key_Hangul_PostHanja = Key.Key_Hangul_PostHanja
  Key_Hangul_Special = Key.Key_Hangul_Special
  Key_Dead_Grave = Key.Key_Dead_Grave
  Key_Dead_Acute = Key.Key_Dead_Acute
  Key_Dead_Circumflex = Key.Key_Dead_Circumflex
  Key_Dead_Tilde = Key.Key_Dead_Tilde
  Key_Dead_Macron = Key.Key_Dead_Macron
  Key_Dead_Breve = Key.Key_Dead_Breve
  Key_Dead_Abovedot = Key.Key_Dead_Abovedot
  Key_Dead_Diaeresis = Key.Key_Dead_Diaeresis
  Key_Dead_Abovering = Key.Key_Dead_Abovering
  Key_Dead_Doubleacute = Key.Key_Dead_Doubleacute
  Key_Dead_Caron = Key.Key_Dead_Caron
  Key_Dead_Cedilla = Key.Key_Dead_Cedilla
  Key_Dead_Ogonek = Key.Key_Dead_Ogonek
  Key_Dead_Iota = Key.Key_Dead_Iota
  Key_Dead_Voiced_Sound = Key.Key_Dead_Voiced_Sound
  Key_Dead_Semivoiced_Sound = Key.Key_Dead_Semivoiced_Sound
  Key_Dead_Belowdot = Key.Key_Dead_Belowdot
  Key_Dead_Hook = Key.Key_Dead_Hook
  Key_Dead_Horn = Key.Key_Dead_Horn
  Key_Dead_Stroke = Key.Key_Dead_Stroke
  Key_Dead_Abovecomma = Key.Key_Dead_Abovecomma
  Key_Dead_Abovereversedcomma = Key.Key_Dead_Abovereversedcomma
  Key_Dead_Doublegrave = Key.Key_Dead_Doublegrave
  Key_Dead_Belowring = Key.Key_Dead_Belowring
  Key_Dead_Belowmacron = Key.Key_Dead_Belowmacron
  Key_Dead_Belowcircumflex = Key.Key_Dead_Belowcircumflex
  Key_Dead_Belowtilde = Key.Key_Dead_Belowtilde
  Key_Dead_Belowbreve = Key.Key_Dead_Belowbreve
  Key_Dead_Belowdiaeresis = Key.Key_Dead_Belowdiaeresis
  Key_Dead_Invertedbreve = Key.Key_Dead_Invertedbreve
  Key_Dead_Belowcomma = Key.Key_Dead_Belowcomma
  Key_Dead_Currency = Key.Key_Dead_Currency
  Key_Dead_a = Key.Key_Dead_a
  Key_Dead_A = Key.Key_Dead_A
  Key_Dead_e = Key.Key_Dead_e
  Key_Dead_E = Key.Key_Dead_E
  Key_Dead_i = Key.Key_Dead_i
  Key_Dead_I = Key.Key_Dead_I
  Key_Dead_o = Key.Key_Dead_o
  Key_Dead_O = Key.Key_Dead_O
  Key_Dead_u = Key.Key_Dead_u
  Key_Dead_U = Key.Key_Dead_U
  Key_Dead_Small_Schwa = Key.Key_Dead_Small_Schwa
  Key_Dead_Capital_Schwa = Key.Key_Dead_Capital_Schwa
  Key_Dead_Greek = Key.Key_Dead_Greek
  Key_Dead_Lowline = Key.Key_Dead_Lowline
  Key_Dead_Aboveverticalline = Key.Key_Dead_Aboveverticalline
  Key_Dead_Belowverticalline = Key.Key_Dead_Belowverticalline
  Key_Dead_Longsolidusoverlay = Key.Key_Dead_Longsolidusoverlay
  Key_Back = Key.Key_Back
  Key_Forward = Key.Key_Forward
  Key_Stop = Key.Key_Stop
  Key_Refresh = Key.Key_Refresh
  Key_VolumeDown = Key.Key_VolumeDown
  Key_VolumeMute = Key.Key_VolumeMute
  Key_VolumeUp = Key.Key_VolumeUp
  Key_BassBoost = Key.Key_BassBoost
  Key_BassUp = Key.Key_BassUp
  Key_BassDown = Key.Key_BassDown
  Key_TrebleUp = Key.Key_TrebleUp
  Key_TrebleDown = Key.Key_TrebleDown
  Key_MediaPlay = Key.Key_MediaPlay
  Key_MediaStop = Key.Key_MediaStop
  Key_MediaPrevious = Key.Key_MediaPrevious
  Key_MediaNext = Key.Key_MediaNext
  Key_MediaRecord = Key.Key_MediaRecord
  Key_MediaPause = Key.Key_MediaPause
  Key_MediaTogglePlayPause = Key.Key_MediaTogglePlayPause
  Key_HomePage = Key.Key_HomePage
  Key_Favorites = Key.Key_Favorites
  Key_Search = Key.Key_Search
  Key_Standby = Key.Key_Standby
  Key_OpenUrl = Key.Key_OpenUrl
  Key_LaunchMail = Key.Key_LaunchMail
  Key_LaunchMedia = Key.Key_LaunchMedia
  Key_Launch0 = Key.Key_Launch0
  Key_Launch1 = Key.Key_Launch1
  Key_Launch2 = Key.Key_Launch2
  Key_Launch3 = Key.Key_Launch3
  Key_Launch4 = Key.Key_Launch4
  Key_Launch5 = Key.Key_Launch5
  Key_Launch6 = Key.Key_Launch6
  Key_Launch7 = Key.Key_Launch7
  Key_Launch8 = Key.Key_Launch8
  Key_Launch9 = Key.Key_Launch9
  Key_LaunchA = Key.Key_LaunchA
  Key_LaunchB = Key.Key_LaunchB
  Key_LaunchC = Key.Key_LaunchC
  Key_LaunchD = Key.Key_LaunchD
  Key_LaunchE = Key.Key_LaunchE
  Key_LaunchF = Key.Key_LaunchF
  Key_MonBrightnessUp = Key.Key_MonBrightnessUp
  Key_MonBrightnessDown = Key.Key_MonBrightnessDown
  Key_KeyboardLightOnOff = Key.Key_KeyboardLightOnOff
  Key_KeyboardBrightnessUp = Key.Key_KeyboardBrightnessUp
  Key_KeyboardBrightnessDown = Key.Key_KeyboardBrightnessDown
  Key_PowerOff = Key.Key_PowerOff
  Key_WakeUp = Key.Key_WakeUp
  Key_Eject = Key.Key_Eject
  Key_ScreenSaver = Key.Key_ScreenSaver
  Key_WWW = Key.Key_WWW
  Key_Memo = Key.Key_Memo
  Key_LightBulb = Key.Key_LightBulb
  Key_Shop = Key.Key_Shop
  Key_History = Key.Key_History
  Key_AddFavorite = Key.Key_AddFavorite
  Key_HotLinks = Key.Key_HotLinks
  Key_BrightnessAdjust = Key.Key_BrightnessAdjust
  Key_Finance = Key.Key_Finance
  Key_Community = Key.Key_Community
  Key_AudioRewind = Key.Key_AudioRewind
  Key_BackForward = Key.Key_BackForward
  Key_ApplicationLeft = Key.Key_ApplicationLeft
  Key_ApplicationRight = Key.Key_ApplicationRight
  Key_Book = Key.Key_Book
  Key_CD = Key.Key_CD
  Key_Calculator = Key.Key_Calculator
  Key_ToDoList = Key.Key_ToDoList
  Key_ClearGrab = Key.Key_ClearGrab
  Key_Close = Key.Key_Close
  Key_Copy = Key.Key_Copy
  Key_Cut = Key.Key_Cut
  Key_Display = Key.Key_Display
  Key_DOS = Key.Key_DOS
  Key_Documents = Key.Key_Documents
  Key_Excel = Key.Key_Excel
  Key_Explorer = Key.Key_Explorer
  Key_Game = Key.Key_Game
  Key_Go = Key.Key_Go
  Key_iTouch = Key.Key_iTouch
  Key_LogOff = Key.Key_LogOff
  Key_Market = Key.Key_Market
  Key_Meeting = Key.Key_Meeting
  Key_MenuKB = Key.Key_MenuKB
  Key_MenuPB = Key.Key_MenuPB
  Key_MySites = Key.Key_MySites
  Key_News = Key.Key_News
  Key_OfficeHome = Key.Key_OfficeHome
  Key_Option = Key.Key_Option
  Key_Paste = Key.Key_Paste
  Key_Phone = Key.Key_Phone
  Key_Calendar = Key.Key_Calendar
  Key_Reply = Key.Key_Reply
  Key_Reload = Key.Key_Reload
  Key_RotateWindows = Key.Key_RotateWindows
  Key_RotationPB = Key.Key_RotationPB
  Key_RotationKB = Key.Key_RotationKB
  Key_Save = Key.Key_Save
  Key_Send = Key.Key_Send
  Key_Spell = Key.Key_Spell
  Key_SplitScreen = Key.Key_SplitScreen
  Key_Support = Key.Key_Support
  Key_TaskPane = Key.Key_TaskPane
  Key_Terminal = Key.Key_Terminal
  Key_Tools = Key.Key_Tools
  Key_Travel = Key.Key_Travel
  Key_Video = Key.Key_Video
  Key_Word = Key.Key_Word
  Key_Xfer = Key.Key_Xfer
  Key_ZoomIn = Key.Key_ZoomIn
  Key_ZoomOut = Key.Key_ZoomOut
  Key_Away = Key.Key_Away
  Key_Messenger = Key.Key_Messenger
  Key_WebCam = Key.Key_WebCam
  Key_MailForward = Key.Key_MailForward
  Key_Pictures = Key.Key_Pictures
  Key_Music = Key.Key_Music
  Key_Battery = Key.Key_Battery
  Key_Bluetooth = Key.Key_Bluetooth
  Key_WLAN = Key.Key_WLAN
  Key_UWB = Key.Key_UWB
  Key_AudioForward = Key.Key_AudioForward
  Key_AudioRepeat = Key.Key_AudioRepeat
  Key_AudioRandomPlay = Key.Key_AudioRandomPlay
  Key_Subtitle = Key.Key_Subtitle
  Key_AudioCycleTrack = Key.Key_AudioCycleTrack
  Key_Time = Key.Key_Time
  Key_Hibernate = Key.Key_Hibernate
  Key_View = Key.Key_View
  Key_TopMenu = Key.Key_TopMenu
  Key_PowerDown = Key.Key_PowerDown
  Key_Suspend = Key.Key_Suspend
  Key_ContrastAdjust = Key.Key_ContrastAdjust
  Key_LaunchG = Key.Key_LaunchG
  Key_LaunchH = Key.Key_LaunchH
  Key_TouchpadToggle = Key.Key_TouchpadToggle
  Key_TouchpadOn = Key.Key_TouchpadOn
  Key_TouchpadOff = Key.Key_TouchpadOff
  Key_MicMute = Key.Key_MicMute
  Key_Red = Key.Key_Red
  Key_Green = Key.Key_Green
  Key_Yellow = Key.Key_Yellow
  Key_Blue = Key.Key_Blue
  Key_ChannelUp = Key.Key_ChannelUp
  Key_ChannelDown = Key.Key_ChannelDown
  Key_Guide = Key.Key_Guide
  Key_Info = Key.Key_Info
  Key_Settings = Key.Key_Settings
  Key_MicVolumeUp = Key.Key_MicVolumeUp
  Key_MicVolumeDown = Key.Key_MicVolumeDown
  Key_Keyboard = Key.Key_Keyboard
  Key_New = Key.Key_New
  Key_Open = Key.Key_Open
  Key_Find = Key.Key_Find
  Key_Undo = Key.Key_Undo
  Key_Redo = Key.Key_Redo
  Key_MediaLast = Key.Key_MediaLast
  Key_Select = Key.Key_Select
  Key_Yes = Key.Key_Yes
  Key_No = Key.Key_No
  Key_Cancel = Key.Key_Cancel
  Key_Printer = Key.Key_Printer
  Key_Execute = Key.Key_Execute
  Key_Sleep = Key.Key_Sleep
  Key_Play = Key.Key_Play
  Key_Zoom = Key.Key_Zoom
  Key_Exit = Key.Key_Exit
  Key_Context1 = Key.Key_Context1
  Key_Context2 = Key.Key_Context2
  Key_Context3 = Key.Key_Context3
  Key_Context4 = Key.Key_Context4
  Key_Call = Key.Key_Call
  Key_Hangup = Key.Key_Hangup
  Key_Flip = Key.Key_Flip
  Key_ToggleCallHangup = Key.Key_ToggleCallHangup
  Key_VoiceDial = Key.Key_VoiceDial
  Key_LastNumberRedial = Key.Key_LastNumberRedial
  Key_Camera = Key.Key_Camera
  Key_CameraFocus = Key.Key_CameraFocus
  Key_unknown = Key.Key_unknown
  NoModifier = KeyboardModifier.NoModifier
  ShiftModifier = KeyboardModifier.ShiftModifier
  ControlModifier = KeyboardModifier.ControlModifier
  AltModifier = KeyboardModifier.AltModifier
  MetaModifier = KeyboardModifier.MetaModifier
  KeypadModifier = KeyboardModifier.KeypadModifier
  GroupSwitchModifier = KeyboardModifier.GroupSwitchModifier
  KeyboardModifierMask = KeyboardModifier.KeyboardModifierMask
  LeftToRight = LayoutDirection.LeftToRight
  RightToLeft = LayoutDirection.RightToLeft
  LayoutDirectionAuto = LayoutDirection.LayoutDirectionAuto
  MaskInColor = MaskMode.MaskInColor
  MaskOutColor = MaskMode.MaskOutColor
  MatchExactly = MatchFlag.MatchExactly
  MatchContains = MatchFlag.MatchContains
  MatchStartsWith = MatchFlag.MatchStartsWith
  MatchEndsWith = MatchFlag.MatchEndsWith
  MatchRegularExpression = MatchFlag.MatchRegularExpression
  MatchWildcard = MatchFlag.MatchWildcard
  MatchFixedString = MatchFlag.MatchFixedString
  MatchTypeMask = MatchFlag.MatchTypeMask
  MatchCaseSensitive = MatchFlag.MatchCaseSensitive
  MatchWrap = MatchFlag.MatchWrap
  MatchRecursive = MatchFlag.MatchRecursive
  META = Modifier.META
  SHIFT = Modifier.SHIFT
  CTRL = Modifier.CTRL
  ALT = Modifier.ALT
  MODIFIER_MASK = Modifier.MODIFIER_MASK
  NoButton = MouseButton.NoButton
  LeftButton = MouseButton.LeftButton
  RightButton = MouseButton.RightButton
  MiddleButton = MouseButton.MiddleButton
  BackButton = MouseButton.BackButton
  XButton1 = MouseButton.XButton1
  ExtraButton1 = MouseButton.ExtraButton1
  ForwardButton = MouseButton.ForwardButton
  XButton2 = MouseButton.XButton2
  ExtraButton2 = MouseButton.ExtraButton2
  TaskButton = MouseButton.TaskButton
  ExtraButton3 = MouseButton.ExtraButton3
  ExtraButton4 = MouseButton.ExtraButton4
  ExtraButton5 = MouseButton.ExtraButton5
  ExtraButton6 = MouseButton.ExtraButton6
  ExtraButton7 = MouseButton.ExtraButton7
  ExtraButton8 = MouseButton.ExtraButton8
  ExtraButton9 = MouseButton.ExtraButton9
  ExtraButton10 = MouseButton.ExtraButton10
  ExtraButton11 = MouseButton.ExtraButton11
  ExtraButton12 = MouseButton.ExtraButton12
  ExtraButton13 = MouseButton.ExtraButton13
  ExtraButton14 = MouseButton.ExtraButton14
  ExtraButton15 = MouseButton.ExtraButton15
  ExtraButton16 = MouseButton.ExtraButton16
  ExtraButton17 = MouseButton.ExtraButton17
  ExtraButton18 = MouseButton.ExtraButton18
  ExtraButton19 = MouseButton.ExtraButton19
  ExtraButton20 = MouseButton.ExtraButton20
  ExtraButton21 = MouseButton.ExtraButton21
  ExtraButton22 = MouseButton.ExtraButton22
  ExtraButton23 = MouseButton.ExtraButton23
  ExtraButton24 = MouseButton.ExtraButton24
  AllButtons = MouseButton.AllButtons
  MaxMouseButton = MouseButton.MaxMouseButton
  MouseButtonMask = MouseButton.MouseButtonMask
  NoMouseEventFlag = MouseEventFlag.NoMouseEventFlag
  MouseEventCreatedDoubleClick = MouseEventFlag.MouseEventCreatedDoubleClick
  MouseEventFlagMask = MouseEventFlag.MouseEventFlagMask
  MouseEventNotSynthesized = MouseEventSource.MouseEventNotSynthesized
  MouseEventSynthesizedBySystem = (
      MouseEventSource.MouseEventSynthesizedBySystem)
  MouseEventSynthesizedByQt = MouseEventSource.MouseEventSynthesizedByQt
  MouseEventSynthesizedByApplication = (
      MouseEventSource.MouseEventSynthesizedByApplication)
  BeginNativeGesture = NativeGestureType.BeginNativeGesture
  EndNativeGesture = NativeGestureType.EndNativeGesture
  PanNativeGesture = NativeGestureType.PanNativeGesture
  ZoomNativeGesture = NativeGestureType.ZoomNativeGesture
  SmartZoomNativeGesture = NativeGestureType.SmartZoomNativeGesture
  RotateNativeGesture = NativeGestureType.RotateNativeGesture
  SwipeNativeGesture = NativeGestureType.SwipeNativeGesture
  NavigationModeNone = NavigationMode.NavigationModeNone
  NavigationModeKeypadTabOrder = NavigationMode.NavigationModeKeypadTabOrder
  NavigationModeKeypadDirectional = (
      NavigationMode.NavigationModeKeypadDirectional)
  NavigationModeCursorAuto = NavigationMode.NavigationModeCursorAuto
  NavigationModeCursorForceVisible = (
      NavigationMode.NavigationModeCursorForceVisible)
  Horizontal = Orientation.Horizontal
  Vertical = Orientation.Vertical
  FlatCap = PenCapStyle.FlatCap
  SquareCap = PenCapStyle.SquareCap
  RoundCap = PenCapStyle.RoundCap
  MPenCapStyle = PenCapStyle.MPenCapStyle
  MiterJoin = PenJoinStyle.MiterJoin
  BevelJoin = PenJoinStyle.BevelJoin
  RoundJoin = PenJoinStyle.RoundJoin
  SvgMiterJoin = PenJoinStyle.SvgMiterJoin
  MPenJoinStyle = PenJoinStyle.MPenJoinStyle
  NoPen = PenStyle.NoPen
  SolidLine = PenStyle.SolidLine
  DashLine = PenStyle.DashLine
  DotLine = PenStyle.DotLine
  DashDotLine = PenStyle.DashDotLine
  DashDotDotLine = PenStyle.DashDotDotLine
  CustomDashLine = PenStyle.CustomDashLine
  MPenStyle = PenStyle.MPenStyle
  ReturnByValue = ReturnByValueConstant.ReturnByValue
  PrimaryOrientation = ScreenOrientation.PrimaryOrientation
  PortraitOrientation = ScreenOrientation.PortraitOrientation
  LandscapeOrientation = ScreenOrientation.LandscapeOrientation
  InvertedPortraitOrientation = ScreenOrientation.InvertedPortraitOrientation
  InvertedLandscapeOrientation = (
      ScreenOrientation.InvertedLandscapeOrientation)
  ScrollBarAsNeeded = ScrollBarPolicy.ScrollBarAsNeeded
  ScrollBarAlwaysOff = ScrollBarPolicy.ScrollBarAlwaysOff
  ScrollBarAlwaysOn = ScrollBarPolicy.ScrollBarAlwaysOn
  NoScrollPhase = ScrollPhase.NoScrollPhase
  ScrollBegin = ScrollPhase.ScrollBegin
  ScrollUpdate = ScrollPhase.ScrollUpdate
  ScrollEnd = ScrollPhase.ScrollEnd
  ScrollMomentum = ScrollPhase.ScrollMomentum
  WidgetShortcut = ShortcutContext.WidgetShortcut
  WindowShortcut = ShortcutContext.WindowShortcut
  ApplicationShortcut = ShortcutContext.ApplicationShortcut
  WidgetWithChildrenShortcut = ShortcutContext.WidgetWithChildrenShortcut
  MinimumSize = SizeHint.MinimumSize
  PreferredSize = SizeHint.PreferredSize
  MaximumSize = SizeHint.MaximumSize
  MinimumDescent = SizeHint.MinimumDescent
  NSizeHints = SizeHint.NSizeHints
  AbsoluteSize = SizeMode.AbsoluteSize
  RelativeSize = SizeMode.RelativeSize
  AscendingOrder = SortOrder.AscendingOrder
  DescendingOrder = SortOrder.DescendingOrder
  KeepEmptyParts = SplitBehaviorFlags.KeepEmptyParts
  SkipEmptyParts = SplitBehaviorFlags.SkipEmptyParts
  NoTabFocus = TabFocusBehavior.NoTabFocus
  TabFocusTextControls = TabFocusBehavior.TabFocusTextControls
  TabFocusListControls = TabFocusBehavior.TabFocusListControls
  TabFocusAllControls = TabFocusBehavior.TabFocusAllControls
  ElideLeft = TextElideMode.ElideLeft
  ElideRight = TextElideMode.ElideRight
  ElideMiddle = TextElideMode.ElideMiddle
  ElideNone = TextElideMode.ElideNone
  TextSingleLine = TextFlag.TextSingleLine
  TextDontClip = TextFlag.TextDontClip
  TextExpandTabs = TextFlag.TextExpandTabs
  TextShowMnemonic = TextFlag.TextShowMnemonic
  TextWordWrap = TextFlag.TextWordWrap
  TextWrapAnywhere = TextFlag.TextWrapAnywhere
  TextDontPrint = TextFlag.TextDontPrint
  TextIncludeTrailingSpaces = TextFlag.TextIncludeTrailingSpaces
  TextHideMnemonic = TextFlag.TextHideMnemonic
  TextJustificationForced = TextFlag.TextJustificationForced
  TextForceLeftToRight = TextFlag.TextForceLeftToRight
  TextForceRightToLeft = TextFlag.TextForceRightToLeft
  TextLongestVariant = TextFlag.TextLongestVariant
  PlainText = TextFormat.PlainText
  RichText = TextFormat.RichText
  AutoText = TextFormat.AutoText
  MarkdownText = TextFormat.MarkdownText
  NoTextInteraction = TextInteractionFlag.NoTextInteraction
  TextSelectableByMouse = TextInteractionFlag.TextSelectableByMouse
  TextSelectableByKeyboard = TextInteractionFlag.TextSelectableByKeyboard
  LinksAccessibleByMouse = TextInteractionFlag.LinksAccessibleByMouse
  LinksAccessibleByKeyboard = TextInteractionFlag.LinksAccessibleByKeyboard
  TextEditable = TextInteractionFlag.TextEditable
  TextEditorInteraction = TextInteractionFlag.TextEditorInteraction
  TextBrowserInteraction = TextInteractionFlag.TextBrowserInteraction
  StretchTile = TileRule.StretchTile
  RepeatTile = TileRule.RepeatTile
  RoundTile = TileRule.RoundTile
  LocalTime = TimeSpec.LocalTime
  UTC = TimeSpec.UTC
  OffsetFromUTC = TimeSpec.OffsetFromUTC
  TimeZone = TimeSpec.TimeZone
  PreciseTimer = TimerType.PreciseTimer
  CoarseTimer = TimerType.CoarseTimer
  VeryCoarseTimer = TimerType.VeryCoarseTimer
  LeftToolBarArea = ToolBarArea.LeftToolBarArea
  RightToolBarArea = ToolBarArea.RightToolBarArea
  TopToolBarArea = ToolBarArea.TopToolBarArea
  BottomToolBarArea = ToolBarArea.BottomToolBarArea
  ToolBarArea_Mask = ToolBarArea.ToolBarArea_Mask
  AllToolBarAreas = ToolBarArea.AllToolBarAreas
  NoToolBarArea = ToolBarArea.NoToolBarArea
  NToolBarAreas = ToolBarAreaSizes.NToolBarAreas
  ToolButtonIconOnly = ToolButtonStyle.ToolButtonIconOnly
  ToolButtonTextOnly = ToolButtonStyle.ToolButtonTextOnly
  ToolButtonTextBesideIcon = ToolButtonStyle.ToolButtonTextBesideIcon
  ToolButtonTextUnderIcon = ToolButtonStyle.ToolButtonTextUnderIcon
  ToolButtonFollowStyle = ToolButtonStyle.ToolButtonFollowStyle
  TouchPointUnknownState = TouchPointState.TouchPointUnknownState
  TouchPointPressed = TouchPointState.TouchPointPressed
  TouchPointMoved = TouchPointState.TouchPointMoved
  TouchPointStationary = TouchPointState.TouchPointStationary
  TouchPointReleased = TouchPointState.TouchPointReleased
  FastTransformation = TransformationMode.FastTransformation
  SmoothTransformation = TransformationMode.SmoothTransformation
  UI_General = UIEffect.UI_General
  UI_AnimateMenu = UIEffect.UI_AnimateMenu
  UI_FadeMenu = UIEffect.UI_FadeMenu
  UI_AnimateCombo = UIEffect.UI_AnimateCombo
  UI_AnimateTooltip = UIEffect.UI_AnimateTooltip
  UI_FadeTooltip = UIEffect.UI_FadeTooltip
  UI_AnimateToolBox = UIEffect.UI_AnimateToolBox
  WhiteSpaceNormal = WhiteSpaceMode.WhiteSpaceNormal
  WhiteSpacePre = WhiteSpaceMode.WhiteSpacePre
  WhiteSpaceNoWrap = WhiteSpaceMode.WhiteSpaceNoWrap
  WhiteSpaceModeUndefined = WhiteSpaceMode.WhiteSpaceModeUndefined
  WA_Disabled = WidgetAttribute.WA_Disabled
  WA_UnderMouse = WidgetAttribute.WA_UnderMouse
  WA_MouseTracking = WidgetAttribute.WA_MouseTracking
  WA_OpaquePaintEvent = WidgetAttribute.WA_OpaquePaintEvent
  WA_StaticContents = WidgetAttribute.WA_StaticContents
  WA_LaidOut = WidgetAttribute.WA_LaidOut
  WA_PaintOnScreen = WidgetAttribute.WA_PaintOnScreen
  WA_NoSystemBackground = WidgetAttribute.WA_NoSystemBackground
  WA_UpdatesDisabled = WidgetAttribute.WA_UpdatesDisabled
  WA_Mapped = WidgetAttribute.WA_Mapped
  WA_InputMethodEnabled = WidgetAttribute.WA_InputMethodEnabled
  WA_WState_Visible = WidgetAttribute.WA_WState_Visible
  WA_WState_Hidden = WidgetAttribute.WA_WState_Hidden
  WA_ForceDisabled = WidgetAttribute.WA_ForceDisabled
  WA_KeyCompression = WidgetAttribute.WA_KeyCompression
  WA_PendingMoveEvent = WidgetAttribute.WA_PendingMoveEvent
  WA_PendingResizeEvent = WidgetAttribute.WA_PendingResizeEvent
  WA_SetPalette = WidgetAttribute.WA_SetPalette
  WA_SetFont = WidgetAttribute.WA_SetFont
  WA_SetCursor = WidgetAttribute.WA_SetCursor
  WA_NoChildEventsFromChildren = WidgetAttribute.WA_NoChildEventsFromChildren
  WA_WindowModified = WidgetAttribute.WA_WindowModified
  WA_Resized = WidgetAttribute.WA_Resized
  WA_Moved = WidgetAttribute.WA_Moved
  WA_PendingUpdate = WidgetAttribute.WA_PendingUpdate
  WA_InvalidSize = WidgetAttribute.WA_InvalidSize
  WA_CustomWhatsThis = WidgetAttribute.WA_CustomWhatsThis
  WA_LayoutOnEntireRect = WidgetAttribute.WA_LayoutOnEntireRect
  WA_OutsideWSRange = WidgetAttribute.WA_OutsideWSRange
  WA_GrabbedShortcut = WidgetAttribute.WA_GrabbedShortcut
  WA_TransparentForMouseEvents = WidgetAttribute.WA_TransparentForMouseEvents
  WA_PaintUnclipped = WidgetAttribute.WA_PaintUnclipped
  WA_SetWindowIcon = WidgetAttribute.WA_SetWindowIcon
  WA_NoMouseReplay = WidgetAttribute.WA_NoMouseReplay
  WA_DeleteOnClose = WidgetAttribute.WA_DeleteOnClose
  WA_RightToLeft = WidgetAttribute.WA_RightToLeft
  WA_SetLayoutDirection = WidgetAttribute.WA_SetLayoutDirection
  WA_NoChildEventsForParent = WidgetAttribute.WA_NoChildEventsForParent
  WA_ForceUpdatesDisabled = WidgetAttribute.WA_ForceUpdatesDisabled
  WA_WState_Created = WidgetAttribute.WA_WState_Created
  WA_WState_CompressKeys = WidgetAttribute.WA_WState_CompressKeys
  WA_WState_InPaintEvent = WidgetAttribute.WA_WState_InPaintEvent
  WA_WState_Reparented = WidgetAttribute.WA_WState_Reparented
  WA_WState_ConfigPending = WidgetAttribute.WA_WState_ConfigPending
  WA_WState_Polished = WidgetAttribute.WA_WState_Polished
  WA_WState_OwnSizePolicy = WidgetAttribute.WA_WState_OwnSizePolicy
  WA_WState_ExplicitShowHide = WidgetAttribute.WA_WState_ExplicitShowHide
  WA_ShowModal = WidgetAttribute.WA_ShowModal
  WA_MouseNoMask = WidgetAttribute.WA_MouseNoMask
  WA_NoMousePropagation = WidgetAttribute.WA_NoMousePropagation
  WA_Hover = WidgetAttribute.WA_Hover
  WA_InputMethodTransparent = WidgetAttribute.WA_InputMethodTransparent
  WA_QuitOnClose = WidgetAttribute.WA_QuitOnClose
  WA_KeyboardFocusChange = WidgetAttribute.WA_KeyboardFocusChange
  WA_AcceptDrops = WidgetAttribute.WA_AcceptDrops
  WA_DropSiteRegistered = WidgetAttribute.WA_DropSiteRegistered
  WA_WindowPropagation = WidgetAttribute.WA_WindowPropagation
  WA_NoX11EventCompression = WidgetAttribute.WA_NoX11EventCompression
  WA_TintedBackground = WidgetAttribute.WA_TintedBackground
  WA_X11OpenGLOverlay = WidgetAttribute.WA_X11OpenGLOverlay
  WA_AlwaysShowToolTips = WidgetAttribute.WA_AlwaysShowToolTips
  WA_MacOpaqueSizeGrip = WidgetAttribute.WA_MacOpaqueSizeGrip
  WA_SetStyle = WidgetAttribute.WA_SetStyle
  WA_SetLocale = WidgetAttribute.WA_SetLocale
  WA_MacShowFocusRect = WidgetAttribute.WA_MacShowFocusRect
  WA_MacNormalSize = WidgetAttribute.WA_MacNormalSize
  WA_MacSmallSize = WidgetAttribute.WA_MacSmallSize
  WA_MacMiniSize = WidgetAttribute.WA_MacMiniSize
  WA_LayoutUsesWidgetRect = WidgetAttribute.WA_LayoutUsesWidgetRect
  WA_StyledBackground = WidgetAttribute.WA_StyledBackground
  WA_CanHostQMdiSubWindowTitleBar = (
      WidgetAttribute.WA_CanHostQMdiSubWindowTitleBar)
  WA_MacAlwaysShowToolWindow = WidgetAttribute.WA_MacAlwaysShowToolWindow
  WA_StyleSheet = WidgetAttribute.WA_StyleSheet
  WA_ShowWithoutActivating = WidgetAttribute.WA_ShowWithoutActivating
  WA_X11BypassTransientForHint = WidgetAttribute.WA_X11BypassTransientForHint
  WA_NativeWindow = WidgetAttribute.WA_NativeWindow
  WA_DontCreateNativeAncestors = WidgetAttribute.WA_DontCreateNativeAncestors
  WA_DontShowOnScreen = WidgetAttribute.WA_DontShowOnScreen
  WA_X11NetWmWindowTypeDesktop = WidgetAttribute.WA_X11NetWmWindowTypeDesktop
  WA_X11NetWmWindowTypeDock = WidgetAttribute.WA_X11NetWmWindowTypeDock
  WA_X11NetWmWindowTypeToolBar = WidgetAttribute.WA_X11NetWmWindowTypeToolBar
  WA_X11NetWmWindowTypeMenu = WidgetAttribute.WA_X11NetWmWindowTypeMenu
  WA_X11NetWmWindowTypeUtility = WidgetAttribute.WA_X11NetWmWindowTypeUtility
  WA_X11NetWmWindowTypeSplash = WidgetAttribute.WA_X11NetWmWindowTypeSplash
  WA_X11NetWmWindowTypeDialog = WidgetAttribute.WA_X11NetWmWindowTypeDialog
  WA_X11NetWmWindowTypeDropDownMenu = (
      WidgetAttribute.WA_X11NetWmWindowTypeDropDownMenu)
  WA_X11NetWmWindowTypePopupMenu = (
      WidgetAttribute.WA_X11NetWmWindowTypePopupMenu)
  WA_X11NetWmWindowTypeToolTip = WidgetAttribute.WA_X11NetWmWindowTypeToolTip
  WA_X11NetWmWindowTypeNotification = (
      WidgetAttribute.WA_X11NetWmWindowTypeNotification)
  WA_X11NetWmWindowTypeCombo = WidgetAttribute.WA_X11NetWmWindowTypeCombo
  WA_X11NetWmWindowTypeDND = WidgetAttribute.WA_X11NetWmWindowTypeDND
  WA_SetWindowModality = WidgetAttribute.WA_SetWindowModality
  WA_WState_WindowOpacitySet = WidgetAttribute.WA_WState_WindowOpacitySet
  WA_TranslucentBackground = WidgetAttribute.WA_TranslucentBackground
  WA_AcceptTouchEvents = WidgetAttribute.WA_AcceptTouchEvents
  WA_WState_AcceptedTouchBeginEvent = (
      WidgetAttribute.WA_WState_AcceptedTouchBeginEvent)
  WA_TouchPadAcceptSingleTouchEvents = (
      WidgetAttribute.WA_TouchPadAcceptSingleTouchEvents)
  WA_X11DoNotAcceptFocus = WidgetAttribute.WA_X11DoNotAcceptFocus
  WA_AlwaysStackOnTop = WidgetAttribute.WA_AlwaysStackOnTop
  WA_TabletTracking = WidgetAttribute.WA_TabletTracking
  WA_ContentsMarginsRespectsSafeArea = (
      WidgetAttribute.WA_ContentsMarginsRespectsSafeArea)
  WA_StyleSheetTarget = WidgetAttribute.WA_StyleSheetTarget
  WA_AttributeCount = WidgetAttribute.WA_AttributeCount
  NoSection = WindowFrameSection.NoSection
  LeftSection = WindowFrameSection.LeftSection
  TopLeftSection = WindowFrameSection.TopLeftSection
  TopSection = WindowFrameSection.TopSection
  TopRightSection = WindowFrameSection.TopRightSection
  RightSection = WindowFrameSection.RightSection
  BottomRightSection = WindowFrameSection.BottomRightSection
  BottomSection = WindowFrameSection.BottomSection
  BottomLeftSection = WindowFrameSection.BottomLeftSection
  TitleBarArea = WindowFrameSection.TitleBarArea
  NonModal = WindowModality.NonModal
  WindowModal = WindowModality.WindowModal
  ApplicationModal = WindowModality.ApplicationModal
  WindowNoState = WindowState.WindowNoState
  WindowMinimized = WindowState.WindowMinimized
  WindowMaximized = WindowState.WindowMaximized
  WindowFullScreen = WindowState.WindowFullScreen
  WindowActive = WindowState.WindowActive
  Widget = WindowType.Widget
  Window = WindowType.Window
  Dialog = WindowType.Dialog
  Sheet = WindowType.Sheet
  Drawer = WindowType.Drawer
  Popup = WindowType.Popup
  Tool = WindowType.Tool
  ToolTip = WindowType.ToolTip
  SplashScreen = WindowType.SplashScreen
  Desktop = WindowType.Desktop
  SubWindow = WindowType.SubWindow
  ForeignWindow = WindowType.ForeignWindow
  CoverWindow = WindowType.CoverWindow
  WindowType_Mask = WindowType.WindowType_Mask
  MSWindowsFixedSizeDialogHint = WindowType.MSWindowsFixedSizeDialogHint
  MSWindowsOwnDC = WindowType.MSWindowsOwnDC
  BypassWindowManagerHint = WindowType.BypassWindowManagerHint
  X11BypassWindowManagerHint = WindowType.X11BypassWindowManagerHint
  FramelessWindowHint = WindowType.FramelessWindowHint
  WindowTitleHint = WindowType.WindowTitleHint
  WindowSystemMenuHint = WindowType.WindowSystemMenuHint
  WindowMinimizeButtonHint = WindowType.WindowMinimizeButtonHint
  WindowMaximizeButtonHint = WindowType.WindowMaximizeButtonHint
  WindowMinMaxButtonsHint = WindowType.WindowMinMaxButtonsHint
  WindowContextHelpButtonHint = WindowType.WindowContextHelpButtonHint
  WindowShadeButtonHint = WindowType.WindowShadeButtonHint
  WindowStaysOnTopHint = WindowType.WindowStaysOnTopHint
  WindowTransparentForInput = WindowType.WindowTransparentForInput
  WindowOverridesSystemGestures = WindowType.WindowOverridesSystemGestures
  WindowDoesNotAcceptFocus = WindowType.WindowDoesNotAcceptFocus
  MaximizeUsingFullscreenGeometryHint = (
      WindowType.MaximizeUsingFullscreenGeometryHint)
  ExpandedClientAreaHint = WindowType.ExpandedClientAreaHint
  NoTitleBarBackgroundHint = WindowType.NoTitleBarBackgroundHint
  CustomizeWindowHint = WindowType.CustomizeWindowHint
  WindowStaysOnBottomHint = WindowType.WindowStaysOnBottomHint
  WindowCloseButtonHint = WindowType.WindowCloseButtonHint
  MacWindowToolBarButtonHint = WindowType.MacWindowToolBarButtonHint
  BypassGraphicsProxyWidget = WindowType.BypassGraphicsProxyWidget
  NoDropShadowWindowHint = WindowType.NoDropShadowWindowHint
  WindowFullscreenButtonHint = WindowType.WindowFullscreenButtonHint
  Uninitialized = Initialization.Uninitialized
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = 'Qt'
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'Disambiguated_t': '_disambiguated_t',
      'partial_ordering': '_partial_ordering',
      'strong_ordering': '_strong_ordering',
      'weak_ordering': '_weak_ordering',
      'mightBeRichText': '_might_be_rich_text',
      'convertFromPlainText': '_convert_from_plain_text',
      'beginPropertyUpdateGroup': '_begin_property_update_group',
      'endPropertyUpdateGroup': '_end_property_update_group',
      'bin': '_text_stream_functions',
      'oct': '_text_stream_functions',
      'dec': '_text_stream_functions',
      'hex': '_text_stream_functions',
      'showbase': '_text_stream_functions',
      'forcesign': '_text_stream_functions',
      'forcepoint': '_text_stream_functions',
      'noshowbase': '_text_stream_functions',
      'noforcesign': '_text_stream_functions',
      'noforcepoint': '_text_stream_functions',
      'uppercasebase': '_text_stream_functions',
      'uppercasedigits': '_text_stream_functions',
      'lowercasebase': '_text_stream_functions',
      'lowercasedigits': '_text_stream_functions',
      'fixed': '_text_stream_functions',
      'scientific': '_text_stream_functions',
      'left': '_text_stream_functions',
      'right': '_text_stream_functions',
      'center': '_text_stream_functions',
      'endl': '_text_stream_functions',
      'flush': '_text_stream_functions',
      'reset': '_text_stream_functions',
      'bom': '_text_stream_functions',
      'ws': '_text_stream_functions',
      'codecForHtml': '_codec_for_html',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {
      'AlignmentFlag': '_alignment_flag',
      'Alignment': '_alignment_flag',
      'AnchorPoint': '_anchor_point',
      'ApplicationAttribute': '_application_attribute',
      'ApplicationState': '_application_state',
      'ApplicationStates': '_application_state',
      'ArrowType': '_arrow_type',
      'AspectRatioMode': '_aspect_ratio_mode',
      'Axis': '_axis',
      'BGMode': '_b_g_mode',
      'BrushStyle': '_brush_style',
      'CaseSensitivity': '_case_sensitivity',
      'CheckState': '_check_state',
      'ChecksumType': '_checksum_type',
      'ClipOperation': '_clip_operation',
      'ColorScheme': '_color_scheme',
      'ConnectionType': '_connection_type',
      'ContextMenuPolicy': '_context_menu_policy',
      'ContextMenuTrigger': '_context_menu_trigger',
      'ContrastPreference': '_contrast_preference',
      'CoordinateSystem': '_coordinate_system',
      'Corner': '_corner',
      'CursorMoveStyle': '_cursor_move_style',
      'CursorShape': '_cursor_shape',
      'DateFormat': '_date_format',
      'DayOfWeek': '_day_of_week',
      'DockWidgetArea': '_dock_widget_area',
      'DockWidgetAreas': '_dock_widget_area',
      'DockWidgetAreaSizes': '_dock_widget_area_sizes',
      'DropAction': '_drop_action',
      'DropActions': '_drop_action',
      'Edge': '_edge',
      'Edges': '_edge',
      'EnterKeyType': '_enter_key_type',
      'EventPriority': '_event_priority',
      'FillRule': '_fill_rule',
      'FindChildOption': '_find_child_option',
      'FindChildOptions': '_find_child_option',
      'FocusPolicy': '_focus_policy',
      'FocusReason': '_focus_reason',
      'GestureFlag': '_gesture_flag',
      'GestureFlags': '_gesture_flag',
      'GestureState': '_gesture_state',
      'GestureType': '_gesture_type',
      'GlobalColor': '_global_color',
      'HighDpiScaleFactorRoundingPolicy':
          '_high_dpi_scale_factor_rounding_policy',
      'HitTestAccuracy': '_hit_test_accuracy',
      'ImageConversionFlag': '_image_conversion_flag',
      'ImageConversionFlags': '_image_conversion_flag',
      'Initialization': '_initialization',
      'InputMethodHint': '_input_method_hint',
      'InputMethodHints': '_input_method_hint',
      'InputMethodQuery': '_input_method_query',
      'InputMethodQueries': '_input_method_query',
      'ItemDataRole': '_item_data_role',
      'ItemFlag': '_item_flag',
      'ItemFlags': '_item_flag',
      'ItemSelectionMode': '_item_selection_mode',
      'ItemSelectionOperation': '_item_selection_operation',
      'Key': '_key',
      'KeyboardModifier': '_keyboard_modifier',
      'KeyboardModifiers': '_keyboard_modifier',
      'LayoutDirection': '_layout_direction',
      'MaskMode': '_mask_mode',
      'MatchFlag': '_match_flag',
      'MatchFlags': '_match_flag',
      'Modifier': '_modifier',
      'Modifiers': '_modifier',
      'MotionPreference': '_motion_preference',
      'MouseButton': '_mouse_button',
      'MouseButtons': '_mouse_button',
      'MouseEventFlag': '_mouse_event_flag',
      'MouseEventFlags': '_mouse_event_flag',
      'MouseEventSource': '_mouse_event_source',
      'NativeGestureType': '_native_gesture_type',
      'NavigationMode': '_navigation_mode',
      'Orientation': '_orientation',
      'Orientations': '_orientation',
      'PenCapStyle': '_pen_cap_style',
      'PenJoinStyle': '_pen_join_style',
      'PenStyle': '_pen_style',
      'PermissionStatus': '_permission_status',
      'ReturnByValueConstant': '_return_by_value_constant',
      'ScreenOrientation': '_screen_orientation',
      'ScreenOrientations': '_screen_orientation',
      'ScrollBarPolicy': '_scroll_bar_policy',
      'ScrollPhase': '_scroll_phase',
      'ShortcutContext': '_shortcut_context',
      'SizeHint': '_size_hint',
      'SizeMode': '_size_mode',
      'SortOrder': '_sort_order',
      'SplitBehaviorFlags': '_split_behavior_flags',
      'SplitBehavior': '_split_behavior_flags',
      'TabFocusBehavior': '_tab_focus_behavior',
      'TextElideMode': '_text_elide_mode',
      'TextFlag': '_text_flag',
      'TextFormat': '_text_format',
      'TextInteractionFlag': '_text_interaction_flag',
      'TextInteractionFlags': '_text_interaction_flag',
      'TileRule': '_tile_rule',
      'TimeSpec': '_time_spec',
      'TimerId': '_timer_id',
      'TimerType': '_timer_type',
      'ToolBarArea': '_tool_bar_area',
      'ToolBarAreas': '_tool_bar_area',
      'ToolBarAreaSizes': '_tool_bar_area_sizes',
      'ToolButtonStyle': '_tool_button_style',
      'TouchPointState': '_touch_point_state',
      'TouchPointStates': '_touch_point_state',
      'TransformationMode': '_transformation_mode',
      'UIEffect': '_u_i_effect',
      'WhiteSpaceMode': '_white_space_mode',
      'WidgetAttribute': '_widget_attribute',
      'WindowFrameSection': '_window_frame_section',
      'WindowModality': '_window_modality',
      'WindowState': '_window_state',
      'WindowStates': '_window_state',
      'WindowType': '_window_type',
      'WindowFlags': '_window_type',
  }
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {
      'AlignLeft': 'AlignmentFlag',
      'AlignLeading': 'AlignmentFlag',
      'AlignRight': 'AlignmentFlag',
      'AlignTrailing': 'AlignmentFlag',
      'AlignHCenter': 'AlignmentFlag',
      'AlignJustify': 'AlignmentFlag',
      'AlignAbsolute': 'AlignmentFlag',
      'AlignHorizontal_Mask': 'AlignmentFlag',
      'AlignTop': 'AlignmentFlag',
      'AlignBottom': 'AlignmentFlag',
      'AlignVCenter': 'AlignmentFlag',
      'AlignBaseline': 'AlignmentFlag',
      'AlignVertical_Mask': 'AlignmentFlag',
      'AlignCenter': 'AlignmentFlag',
      'AnchorLeft': 'AnchorPoint',
      'AnchorHorizontalCenter': 'AnchorPoint',
      'AnchorRight': 'AnchorPoint',
      'AnchorTop': 'AnchorPoint',
      'AnchorVerticalCenter': 'AnchorPoint',
      'AnchorBottom': 'AnchorPoint',
      'AA_QtQuickUseDefaultSizePolicy': 'ApplicationAttribute',
      'AA_DontShowIconsInMenus': 'ApplicationAttribute',
      'AA_NativeWindows': 'ApplicationAttribute',
      'AA_DontCreateNativeWidgetSiblings': 'ApplicationAttribute',
      'AA_PluginApplication': 'ApplicationAttribute',
      'AA_DontUseNativeMenuBar': 'ApplicationAttribute',
      'AA_MacDontSwapCtrlAndMeta': 'ApplicationAttribute',
      'AA_Use96Dpi': 'ApplicationAttribute',
      'AA_DisableNativeVirtualKeyboard': 'ApplicationAttribute',
      'AA_DontUseNativeMenuWindows': 'ApplicationAttribute',
      'AA_SynthesizeTouchForUnhandledMouseEvents': 'ApplicationAttribute',
      'AA_SynthesizeMouseForUnhandledTouchEvents': 'ApplicationAttribute',
      'AA_UseHighDpiPixmaps': 'ApplicationAttribute',
      'AA_ForceRasterWidgets': 'ApplicationAttribute',
      'AA_UseDesktopOpenGL': 'ApplicationAttribute',
      'AA_UseOpenGLES': 'ApplicationAttribute',
      'AA_UseSoftwareOpenGL': 'ApplicationAttribute',
      'AA_ShareOpenGLContexts': 'ApplicationAttribute',
      'AA_SetPalette': 'ApplicationAttribute',
      'AA_EnableHighDpiScaling': 'ApplicationAttribute',
      'AA_DisableHighDpiScaling': 'ApplicationAttribute',
      'AA_UseStyleSheetPropagationInWidgetStyles': 'ApplicationAttribute',
      'AA_DontUseNativeDialogs': 'ApplicationAttribute',
      'AA_SynthesizeMouseForUnhandledTabletEvents': 'ApplicationAttribute',
      'AA_CompressHighFrequencyEvents': 'ApplicationAttribute',
      'AA_DontCheckOpenGLContextThreadAffinity': 'ApplicationAttribute',
      'AA_DisableShaderDiskCache': 'ApplicationAttribute',
      'AA_DontShowShortcutsInContextMenus': 'ApplicationAttribute',
      'AA_CompressTabletEvents': 'ApplicationAttribute',
      'AA_DisableSessionManager': 'ApplicationAttribute',
      'AA_AttributeCount': 'ApplicationAttribute',
      'ApplicationSuspended': 'ApplicationState',
      'ApplicationHidden': 'ApplicationState',
      'ApplicationInactive': 'ApplicationState',
      'ApplicationActive': 'ApplicationState',
      'NoArrow': 'ArrowType',
      'UpArrow': 'ArrowType',
      'DownArrow': 'ArrowType',
      'LeftArrow': 'ArrowType',
      'RightArrow': 'ArrowType',
      'IgnoreAspectRatio': 'AspectRatioMode',
      'KeepAspectRatio': 'AspectRatioMode',
      'KeepAspectRatioByExpanding': 'AspectRatioMode',
      'XAxis': 'Axis',
      'YAxis': 'Axis',
      'ZAxis': 'Axis',
      'TransparentMode': 'BGMode',
      'OpaqueMode': 'BGMode',
      'NoBrush': 'BrushStyle',
      'SolidPattern': 'BrushStyle',
      'Dense1Pattern': 'BrushStyle',
      'Dense2Pattern': 'BrushStyle',
      'Dense3Pattern': 'BrushStyle',
      'Dense4Pattern': 'BrushStyle',
      'Dense5Pattern': 'BrushStyle',
      'Dense6Pattern': 'BrushStyle',
      'Dense7Pattern': 'BrushStyle',
      'HorPattern': 'BrushStyle',
      'VerPattern': 'BrushStyle',
      'CrossPattern': 'BrushStyle',
      'BDiagPattern': 'BrushStyle',
      'FDiagPattern': 'BrushStyle',
      'DiagCrossPattern': 'BrushStyle',
      'LinearGradientPattern': 'BrushStyle',
      'RadialGradientPattern': 'BrushStyle',
      'ConicalGradientPattern': 'BrushStyle',
      'TexturePattern': 'BrushStyle',
      'CaseInsensitive': 'CaseSensitivity',
      'CaseSensitive': 'CaseSensitivity',
      'Unchecked': 'CheckState',
      'PartiallyChecked': 'CheckState',
      'Checked': 'CheckState',
      'ChecksumIso3309': 'ChecksumType',
      'ChecksumItuV41': 'ChecksumType',
      'NoClip': 'ClipOperation',
      'ReplaceClip': 'ClipOperation',
      'IntersectClip': 'ClipOperation',
      'AutoConnection': 'ConnectionType',
      'DirectConnection': 'ConnectionType',
      'QueuedConnection': 'ConnectionType',
      'BlockingQueuedConnection': 'ConnectionType',
      'UniqueConnection': 'ConnectionType',
      'SingleShotConnection': 'ConnectionType',
      'NoContextMenu': 'ContextMenuPolicy',
      'DefaultContextMenu': 'ContextMenuPolicy',
      'ActionsContextMenu': 'ContextMenuPolicy',
      'CustomContextMenu': 'ContextMenuPolicy',
      'PreventContextMenu': 'ContextMenuPolicy',
      'DeviceCoordinates': 'CoordinateSystem',
      'LogicalCoordinates': 'CoordinateSystem',
      'TopLeftCorner': 'Corner',
      'TopRightCorner': 'Corner',
      'BottomLeftCorner': 'Corner',
      'BottomRightCorner': 'Corner',
      'LogicalMoveStyle': 'CursorMoveStyle',
      'VisualMoveStyle': 'CursorMoveStyle',
      'ArrowCursor': 'CursorShape',
      'UpArrowCursor': 'CursorShape',
      'CrossCursor': 'CursorShape',
      'WaitCursor': 'CursorShape',
      'IBeamCursor': 'CursorShape',
      'SizeVerCursor': 'CursorShape',
      'SizeHorCursor': 'CursorShape',
      'SizeBDiagCursor': 'CursorShape',
      'SizeFDiagCursor': 'CursorShape',
      'SizeAllCursor': 'CursorShape',
      'BlankCursor': 'CursorShape',
      'SplitVCursor': 'CursorShape',
      'SplitHCursor': 'CursorShape',
      'PointingHandCursor': 'CursorShape',
      'ForbiddenCursor': 'CursorShape',
      'WhatsThisCursor': 'CursorShape',
      'BusyCursor': 'CursorShape',
      'OpenHandCursor': 'CursorShape',
      'ClosedHandCursor': 'CursorShape',
      'DragCopyCursor': 'CursorShape',
      'DragMoveCursor': 'CursorShape',
      'DragLinkCursor': 'CursorShape',
      'LastCursor': 'CursorShape',
      'BitmapCursor': 'CursorShape',
      'CustomCursor': 'CursorShape',
      'TextDate': 'DateFormat',
      'ISODate': 'DateFormat',
      'RFC2822Date': 'DateFormat',
      'ISODateWithMs': 'DateFormat',
      'Monday': 'DayOfWeek',
      'Tuesday': 'DayOfWeek',
      'Wednesday': 'DayOfWeek',
      'Thursday': 'DayOfWeek',
      'Friday': 'DayOfWeek',
      'Saturday': 'DayOfWeek',
      'Sunday': 'DayOfWeek',
      'LeftDockWidgetArea': 'DockWidgetArea',
      'RightDockWidgetArea': 'DockWidgetArea',
      'TopDockWidgetArea': 'DockWidgetArea',
      'BottomDockWidgetArea': 'DockWidgetArea',
      'DockWidgetArea_Mask': 'DockWidgetArea',
      'AllDockWidgetAreas': 'DockWidgetArea',
      'NoDockWidgetArea': 'DockWidgetArea',
      'NDockWidgetAreas': 'DockWidgetAreaSizes',
      'CopyAction': 'DropAction',
      'MoveAction': 'DropAction',
      'LinkAction': 'DropAction',
      'ActionMask': 'DropAction',
      'TargetMoveAction': 'DropAction',
      'IgnoreAction': 'DropAction',
      'TopEdge': 'Edge',
      'LeftEdge': 'Edge',
      'RightEdge': 'Edge',
      'BottomEdge': 'Edge',
      'EnterKeyDefault': 'EnterKeyType',
      'EnterKeyReturn': 'EnterKeyType',
      'EnterKeyDone': 'EnterKeyType',
      'EnterKeyGo': 'EnterKeyType',
      'EnterKeySend': 'EnterKeyType',
      'EnterKeySearch': 'EnterKeyType',
      'EnterKeyNext': 'EnterKeyType',
      'EnterKeyPrevious': 'EnterKeyType',
      'HighEventPriority': 'EventPriority',
      'NormalEventPriority': 'EventPriority',
      'LowEventPriority': 'EventPriority',
      'OddEvenFill': 'FillRule',
      'WindingFill': 'FillRule',
      'FindDirectChildrenOnly': 'FindChildOption',
      'FindChildrenRecursively': 'FindChildOption',
      'NoFocus': 'FocusPolicy',
      'TabFocus': 'FocusPolicy',
      'ClickFocus': 'FocusPolicy',
      'StrongFocus': 'FocusPolicy',
      'WheelFocus': 'FocusPolicy',
      'MouseFocusReason': 'FocusReason',
      'TabFocusReason': 'FocusReason',
      'BacktabFocusReason': 'FocusReason',
      'ActiveWindowFocusReason': 'FocusReason',
      'PopupFocusReason': 'FocusReason',
      'ShortcutFocusReason': 'FocusReason',
      'MenuBarFocusReason': 'FocusReason',
      'OtherFocusReason': 'FocusReason',
      'NoFocusReason': 'FocusReason',
      'DontStartGestureOnChildren': 'GestureFlag',
      'ReceivePartialGestures': 'GestureFlag',
      'IgnoredGesturesPropagateToParent': 'GestureFlag',
      'NoGesture': 'GestureState',
      'GestureStarted': 'GestureState',
      'GestureUpdated': 'GestureState',
      'GestureFinished': 'GestureState',
      'GestureCanceled': 'GestureState',
      'TapGesture': 'GestureType',
      'TapAndHoldGesture': 'GestureType',
      'PanGesture': 'GestureType',
      'PinchGesture': 'GestureType',
      'SwipeGesture': 'GestureType',
      'CustomGesture': 'GestureType',
      'LastGestureType': 'GestureType',
      'color0': 'GlobalColor',
      'color1': 'GlobalColor',
      'black': 'GlobalColor',
      'white': 'GlobalColor',
      'darkGray': 'GlobalColor',
      'gray': 'GlobalColor',
      'lightGray': 'GlobalColor',
      'red': 'GlobalColor',
      'green': 'GlobalColor',
      'blue': 'GlobalColor',
      'cyan': 'GlobalColor',
      'magenta': 'GlobalColor',
      'yellow': 'GlobalColor',
      'darkRed': 'GlobalColor',
      'darkGreen': 'GlobalColor',
      'darkBlue': 'GlobalColor',
      'darkCyan': 'GlobalColor',
      'darkMagenta': 'GlobalColor',
      'darkYellow': 'GlobalColor',
      'transparent': 'GlobalColor',
      'ExactHit': 'HitTestAccuracy',
      'FuzzyHit': 'HitTestAccuracy',
      'ColorMode_Mask': 'ImageConversionFlag',
      'AutoColor': 'ImageConversionFlag',
      'ColorOnly': 'ImageConversionFlag',
      'MonoOnly': 'ImageConversionFlag',
      'AlphaDither_Mask': 'ImageConversionFlag',
      'ThresholdAlphaDither': 'ImageConversionFlag',
      'OrderedAlphaDither': 'ImageConversionFlag',
      'DiffuseAlphaDither': 'ImageConversionFlag',
      'NoAlpha': 'ImageConversionFlag',
      'Dither_Mask': 'ImageConversionFlag',
      'DiffuseDither': 'ImageConversionFlag',
      'OrderedDither': 'ImageConversionFlag',
      'ThresholdDither': 'ImageConversionFlag',
      'DitherMode_Mask': 'ImageConversionFlag',
      'AutoDither': 'ImageConversionFlag',
      'PreferDither': 'ImageConversionFlag',
      'AvoidDither': 'ImageConversionFlag',
      'NoOpaqueDetection': 'ImageConversionFlag',
      'NoFormatConversion': 'ImageConversionFlag',
      'ImhNone': 'InputMethodHint',
      'ImhHiddenText': 'InputMethodHint',
      'ImhSensitiveData': 'InputMethodHint',
      'ImhNoAutoUppercase': 'InputMethodHint',
      'ImhPreferNumbers': 'InputMethodHint',
      'ImhPreferUppercase': 'InputMethodHint',
      'ImhPreferLowercase': 'InputMethodHint',
      'ImhNoPredictiveText': 'InputMethodHint',
      'ImhDate': 'InputMethodHint',
      'ImhTime': 'InputMethodHint',
      'ImhPreferLatin': 'InputMethodHint',
      'ImhMultiLine': 'InputMethodHint',
      'ImhNoEditMenu': 'InputMethodHint',
      'ImhNoTextHandles': 'InputMethodHint',
      'ImhNoFullscreen': 'InputMethodHint',
      'ImhDigitsOnly': 'InputMethodHint',
      'ImhFormattedNumbersOnly': 'InputMethodHint',
      'ImhUppercaseOnly': 'InputMethodHint',
      'ImhLowercaseOnly': 'InputMethodHint',
      'ImhDialableCharactersOnly': 'InputMethodHint',
      'ImhEmailCharactersOnly': 'InputMethodHint',
      'ImhUrlCharactersOnly': 'InputMethodHint',
      'ImhLatinOnly': 'InputMethodHint',
      'ImhDecimalNumbersOnly': 'InputMethodHint',
      'ImhExclusiveInputMask': 'InputMethodHint',
      'ImEnabled': 'InputMethodQuery',
      'ImCursorRectangle': 'InputMethodQuery',
      'ImFont': 'InputMethodQuery',
      'ImCursorPosition': 'InputMethodQuery',
      'ImSurroundingText': 'InputMethodQuery',
      'ImCurrentSelection': 'InputMethodQuery',
      'ImMaximumTextLength': 'InputMethodQuery',
      'ImAnchorPosition': 'InputMethodQuery',
      'ImHints': 'InputMethodQuery',
      'ImPreferredLanguage': 'InputMethodQuery',
      'ImAbsolutePosition': 'InputMethodQuery',
      'ImTextBeforeCursor': 'InputMethodQuery',
      'ImTextAfterCursor': 'InputMethodQuery',
      'ImEnterKeyType': 'InputMethodQuery',
      'ImAnchorRectangle': 'InputMethodQuery',
      'ImInputItemClipRectangle': 'InputMethodQuery',
      'ImReadOnly': 'InputMethodQuery',
      'ImPlatformData': 'InputMethodQuery',
      'ImQueryInput': 'InputMethodQuery',
      'ImQueryAll': 'InputMethodQuery',
      'DisplayRole': 'ItemDataRole',
      'DecorationRole': 'ItemDataRole',
      'EditRole': 'ItemDataRole',
      'ToolTipRole': 'ItemDataRole',
      'StatusTipRole': 'ItemDataRole',
      'WhatsThisRole': 'ItemDataRole',
      'FontRole': 'ItemDataRole',
      'TextAlignmentRole': 'ItemDataRole',
      'BackgroundRole': 'ItemDataRole',
      'ForegroundRole': 'ItemDataRole',
      'CheckStateRole': 'ItemDataRole',
      'AccessibleTextRole': 'ItemDataRole',
      'AccessibleDescriptionRole': 'ItemDataRole',
      'SizeHintRole': 'ItemDataRole',
      'InitialSortOrderRole': 'ItemDataRole',
      'DisplayPropertyRole': 'ItemDataRole',
      'DecorationPropertyRole': 'ItemDataRole',
      'ToolTipPropertyRole': 'ItemDataRole',
      'StatusTipPropertyRole': 'ItemDataRole',
      'WhatsThisPropertyRole': 'ItemDataRole',
      'RangeModelDataRole': 'ItemDataRole',
      'RangeModelAdapterRole': 'ItemDataRole',
      'UserRole': 'ItemDataRole',
      'StandardItemFlagsRole': 'ItemDataRole',
      'FileInfoRole': 'ItemDataRole',
      'RemoteObjectsCacheRole': 'ItemDataRole',
      'NoItemFlags': 'ItemFlag',
      'ItemIsSelectable': 'ItemFlag',
      'ItemIsEditable': 'ItemFlag',
      'ItemIsDragEnabled': 'ItemFlag',
      'ItemIsDropEnabled': 'ItemFlag',
      'ItemIsUserCheckable': 'ItemFlag',
      'ItemIsEnabled': 'ItemFlag',
      'ItemIsAutoTristate': 'ItemFlag',
      'ItemNeverHasChildren': 'ItemFlag',
      'ItemIsUserTristate': 'ItemFlag',
      'ContainsItemShape': 'ItemSelectionMode',
      'IntersectsItemShape': 'ItemSelectionMode',
      'ContainsItemBoundingRect': 'ItemSelectionMode',
      'IntersectsItemBoundingRect': 'ItemSelectionMode',
      'ReplaceSelection': 'ItemSelectionOperation',
      'AddToSelection': 'ItemSelectionOperation',
      'Key_Space': 'Key',
      'Key_Any': 'Key',
      'Key_Exclam': 'Key',
      'Key_QuoteDbl': 'Key',
      'Key_NumberSign': 'Key',
      'Key_Dollar': 'Key',
      'Key_Percent': 'Key',
      'Key_Ampersand': 'Key',
      'Key_Apostrophe': 'Key',
      'Key_ParenLeft': 'Key',
      'Key_ParenRight': 'Key',
      'Key_Asterisk': 'Key',
      'Key_Plus': 'Key',
      'Key_Comma': 'Key',
      'Key_Minus': 'Key',
      'Key_Period': 'Key',
      'Key_Slash': 'Key',
      'Key_0': 'Key',
      'Key_1': 'Key',
      'Key_2': 'Key',
      'Key_3': 'Key',
      'Key_4': 'Key',
      'Key_5': 'Key',
      'Key_6': 'Key',
      'Key_7': 'Key',
      'Key_8': 'Key',
      'Key_9': 'Key',
      'Key_Colon': 'Key',
      'Key_Semicolon': 'Key',
      'Key_Less': 'Key',
      'Key_Equal': 'Key',
      'Key_Greater': 'Key',
      'Key_Question': 'Key',
      'Key_At': 'Key',
      'Key_A': 'Key',
      'Key_B': 'Key',
      'Key_C': 'Key',
      'Key_D': 'Key',
      'Key_E': 'Key',
      'Key_F': 'Key',
      'Key_G': 'Key',
      'Key_H': 'Key',
      'Key_I': 'Key',
      'Key_J': 'Key',
      'Key_K': 'Key',
      'Key_L': 'Key',
      'Key_M': 'Key',
      'Key_N': 'Key',
      'Key_O': 'Key',
      'Key_P': 'Key',
      'Key_Q': 'Key',
      'Key_R': 'Key',
      'Key_S': 'Key',
      'Key_T': 'Key',
      'Key_U': 'Key',
      'Key_V': 'Key',
      'Key_W': 'Key',
      'Key_X': 'Key',
      'Key_Y': 'Key',
      'Key_Z': 'Key',
      'Key_BracketLeft': 'Key',
      'Key_Backslash': 'Key',
      'Key_BracketRight': 'Key',
      'Key_AsciiCircum': 'Key',
      'Key_Underscore': 'Key',
      'Key_QuoteLeft': 'Key',
      'Key_BraceLeft': 'Key',
      'Key_Bar': 'Key',
      'Key_BraceRight': 'Key',
      'Key_AsciiTilde': 'Key',
      'Key_nobreakspace': 'Key',
      'Key_exclamdown': 'Key',
      'Key_cent': 'Key',
      'Key_sterling': 'Key',
      'Key_currency': 'Key',
      'Key_yen': 'Key',
      'Key_brokenbar': 'Key',
      'Key_section': 'Key',
      'Key_diaeresis': 'Key',
      'Key_copyright': 'Key',
      'Key_ordfeminine': 'Key',
      'Key_guillemotleft': 'Key',
      'Key_notsign': 'Key',
      'Key_hyphen': 'Key',
      'Key_registered': 'Key',
      'Key_macron': 'Key',
      'Key_degree': 'Key',
      'Key_plusminus': 'Key',
      'Key_twosuperior': 'Key',
      'Key_threesuperior': 'Key',
      'Key_acute': 'Key',
      'Key_micro': 'Key',
      'Key_mu': 'Key',
      'Key_paragraph': 'Key',
      'Key_periodcentered': 'Key',
      'Key_cedilla': 'Key',
      'Key_onesuperior': 'Key',
      'Key_masculine': 'Key',
      'Key_guillemotright': 'Key',
      'Key_onequarter': 'Key',
      'Key_onehalf': 'Key',
      'Key_threequarters': 'Key',
      'Key_questiondown': 'Key',
      'Key_Agrave': 'Key',
      'Key_Aacute': 'Key',
      'Key_Acircumflex': 'Key',
      'Key_Atilde': 'Key',
      'Key_Adiaeresis': 'Key',
      'Key_Aring': 'Key',
      'Key_AE': 'Key',
      'Key_Ccedilla': 'Key',
      'Key_Egrave': 'Key',
      'Key_Eacute': 'Key',
      'Key_Ecircumflex': 'Key',
      'Key_Ediaeresis': 'Key',
      'Key_Igrave': 'Key',
      'Key_Iacute': 'Key',
      'Key_Icircumflex': 'Key',
      'Key_Idiaeresis': 'Key',
      'Key_ETH': 'Key',
      'Key_Ntilde': 'Key',
      'Key_Ograve': 'Key',
      'Key_Oacute': 'Key',
      'Key_Ocircumflex': 'Key',
      'Key_Otilde': 'Key',
      'Key_Odiaeresis': 'Key',
      'Key_multiply': 'Key',
      'Key_Ooblique': 'Key',
      'Key_Ugrave': 'Key',
      'Key_Uacute': 'Key',
      'Key_Ucircumflex': 'Key',
      'Key_Udiaeresis': 'Key',
      'Key_Yacute': 'Key',
      'Key_THORN': 'Key',
      'Key_ssharp': 'Key',
      'Key_division': 'Key',
      'Key_ydiaeresis': 'Key',
      'Key_Escape': 'Key',
      'Key_Tab': 'Key',
      'Key_Backtab': 'Key',
      'Key_Backspace': 'Key',
      'Key_Return': 'Key',
      'Key_Enter': 'Key',
      'Key_Insert': 'Key',
      'Key_Delete': 'Key',
      'Key_Pause': 'Key',
      'Key_Print': 'Key',
      'Key_SysReq': 'Key',
      'Key_Clear': 'Key',
      'Key_Home': 'Key',
      'Key_End': 'Key',
      'Key_Left': 'Key',
      'Key_Up': 'Key',
      'Key_Right': 'Key',
      'Key_Down': 'Key',
      'Key_PageUp': 'Key',
      'Key_PageDown': 'Key',
      'Key_Shift': 'Key',
      'Key_Control': 'Key',
      'Key_Meta': 'Key',
      'Key_Alt': 'Key',
      'Key_CapsLock': 'Key',
      'Key_NumLock': 'Key',
      'Key_ScrollLock': 'Key',
      'Key_F1': 'Key',
      'Key_F2': 'Key',
      'Key_F3': 'Key',
      'Key_F4': 'Key',
      'Key_F5': 'Key',
      'Key_F6': 'Key',
      'Key_F7': 'Key',
      'Key_F8': 'Key',
      'Key_F9': 'Key',
      'Key_F10': 'Key',
      'Key_F11': 'Key',
      'Key_F12': 'Key',
      'Key_F13': 'Key',
      'Key_F14': 'Key',
      'Key_F15': 'Key',
      'Key_F16': 'Key',
      'Key_F17': 'Key',
      'Key_F18': 'Key',
      'Key_F19': 'Key',
      'Key_F20': 'Key',
      'Key_F21': 'Key',
      'Key_F22': 'Key',
      'Key_F23': 'Key',
      'Key_F24': 'Key',
      'Key_F25': 'Key',
      'Key_F26': 'Key',
      'Key_F27': 'Key',
      'Key_F28': 'Key',
      'Key_F29': 'Key',
      'Key_F30': 'Key',
      'Key_F31': 'Key',
      'Key_F32': 'Key',
      'Key_F33': 'Key',
      'Key_F34': 'Key',
      'Key_F35': 'Key',
      'Key_Super_L': 'Key',
      'Key_Super_R': 'Key',
      'Key_Menu': 'Key',
      'Key_Hyper_L': 'Key',
      'Key_Hyper_R': 'Key',
      'Key_Help': 'Key',
      'Key_Direction_L': 'Key',
      'Key_Direction_R': 'Key',
      'Key_AltGr': 'Key',
      'Key_Multi_key': 'Key',
      'Key_Codeinput': 'Key',
      'Key_SingleCandidate': 'Key',
      'Key_MultipleCandidate': 'Key',
      'Key_PreviousCandidate': 'Key',
      'Key_Mode_switch': 'Key',
      'Key_Kanji': 'Key',
      'Key_Muhenkan': 'Key',
      'Key_Henkan': 'Key',
      'Key_Romaji': 'Key',
      'Key_Hiragana': 'Key',
      'Key_Katakana': 'Key',
      'Key_Hiragana_Katakana': 'Key',
      'Key_Zenkaku': 'Key',
      'Key_Hankaku': 'Key',
      'Key_Zenkaku_Hankaku': 'Key',
      'Key_Touroku': 'Key',
      'Key_Massyo': 'Key',
      'Key_Kana_Lock': 'Key',
      'Key_Kana_Shift': 'Key',
      'Key_Eisu_Shift': 'Key',
      'Key_Eisu_toggle': 'Key',
      'Key_Hangul': 'Key',
      'Key_Hangul_Start': 'Key',
      'Key_Hangul_End': 'Key',
      'Key_Hangul_Hanja': 'Key',
      'Key_Hangul_Jamo': 'Key',
      'Key_Hangul_Romaja': 'Key',
      'Key_Hangul_Jeonja': 'Key',
      'Key_Hangul_Banja': 'Key',
      'Key_Hangul_PreHanja': 'Key',
      'Key_Hangul_PostHanja': 'Key',
      'Key_Hangul_Special': 'Key',
      'Key_Dead_Grave': 'Key',
      'Key_Dead_Acute': 'Key',
      'Key_Dead_Circumflex': 'Key',
      'Key_Dead_Tilde': 'Key',
      'Key_Dead_Macron': 'Key',
      'Key_Dead_Breve': 'Key',
      'Key_Dead_Abovedot': 'Key',
      'Key_Dead_Diaeresis': 'Key',
      'Key_Dead_Abovering': 'Key',
      'Key_Dead_Doubleacute': 'Key',
      'Key_Dead_Caron': 'Key',
      'Key_Dead_Cedilla': 'Key',
      'Key_Dead_Ogonek': 'Key',
      'Key_Dead_Iota': 'Key',
      'Key_Dead_Voiced_Sound': 'Key',
      'Key_Dead_Semivoiced_Sound': 'Key',
      'Key_Dead_Belowdot': 'Key',
      'Key_Dead_Hook': 'Key',
      'Key_Dead_Horn': 'Key',
      'Key_Dead_Stroke': 'Key',
      'Key_Dead_Abovecomma': 'Key',
      'Key_Dead_Abovereversedcomma': 'Key',
      'Key_Dead_Doublegrave': 'Key',
      'Key_Dead_Belowring': 'Key',
      'Key_Dead_Belowmacron': 'Key',
      'Key_Dead_Belowcircumflex': 'Key',
      'Key_Dead_Belowtilde': 'Key',
      'Key_Dead_Belowbreve': 'Key',
      'Key_Dead_Belowdiaeresis': 'Key',
      'Key_Dead_Invertedbreve': 'Key',
      'Key_Dead_Belowcomma': 'Key',
      'Key_Dead_Currency': 'Key',
      'Key_Dead_a': 'Key',
      'Key_Dead_A': 'Key',
      'Key_Dead_e': 'Key',
      'Key_Dead_E': 'Key',
      'Key_Dead_i': 'Key',
      'Key_Dead_I': 'Key',
      'Key_Dead_o': 'Key',
      'Key_Dead_O': 'Key',
      'Key_Dead_u': 'Key',
      'Key_Dead_U': 'Key',
      'Key_Dead_Small_Schwa': 'Key',
      'Key_Dead_Capital_Schwa': 'Key',
      'Key_Dead_Greek': 'Key',
      'Key_Dead_Lowline': 'Key',
      'Key_Dead_Aboveverticalline': 'Key',
      'Key_Dead_Belowverticalline': 'Key',
      'Key_Dead_Longsolidusoverlay': 'Key',
      'Key_Back': 'Key',
      'Key_Forward': 'Key',
      'Key_Stop': 'Key',
      'Key_Refresh': 'Key',
      'Key_VolumeDown': 'Key',
      'Key_VolumeMute': 'Key',
      'Key_VolumeUp': 'Key',
      'Key_BassBoost': 'Key',
      'Key_BassUp': 'Key',
      'Key_BassDown': 'Key',
      'Key_TrebleUp': 'Key',
      'Key_TrebleDown': 'Key',
      'Key_MediaPlay': 'Key',
      'Key_MediaStop': 'Key',
      'Key_MediaPrevious': 'Key',
      'Key_MediaNext': 'Key',
      'Key_MediaRecord': 'Key',
      'Key_MediaPause': 'Key',
      'Key_MediaTogglePlayPause': 'Key',
      'Key_HomePage': 'Key',
      'Key_Favorites': 'Key',
      'Key_Search': 'Key',
      'Key_Standby': 'Key',
      'Key_OpenUrl': 'Key',
      'Key_LaunchMail': 'Key',
      'Key_LaunchMedia': 'Key',
      'Key_Launch0': 'Key',
      'Key_Launch1': 'Key',
      'Key_Launch2': 'Key',
      'Key_Launch3': 'Key',
      'Key_Launch4': 'Key',
      'Key_Launch5': 'Key',
      'Key_Launch6': 'Key',
      'Key_Launch7': 'Key',
      'Key_Launch8': 'Key',
      'Key_Launch9': 'Key',
      'Key_LaunchA': 'Key',
      'Key_LaunchB': 'Key',
      'Key_LaunchC': 'Key',
      'Key_LaunchD': 'Key',
      'Key_LaunchE': 'Key',
      'Key_LaunchF': 'Key',
      'Key_MonBrightnessUp': 'Key',
      'Key_MonBrightnessDown': 'Key',
      'Key_KeyboardLightOnOff': 'Key',
      'Key_KeyboardBrightnessUp': 'Key',
      'Key_KeyboardBrightnessDown': 'Key',
      'Key_PowerOff': 'Key',
      'Key_WakeUp': 'Key',
      'Key_Eject': 'Key',
      'Key_ScreenSaver': 'Key',
      'Key_WWW': 'Key',
      'Key_Memo': 'Key',
      'Key_LightBulb': 'Key',
      'Key_Shop': 'Key',
      'Key_History': 'Key',
      'Key_AddFavorite': 'Key',
      'Key_HotLinks': 'Key',
      'Key_BrightnessAdjust': 'Key',
      'Key_Finance': 'Key',
      'Key_Community': 'Key',
      'Key_AudioRewind': 'Key',
      'Key_BackForward': 'Key',
      'Key_ApplicationLeft': 'Key',
      'Key_ApplicationRight': 'Key',
      'Key_Book': 'Key',
      'Key_CD': 'Key',
      'Key_Calculator': 'Key',
      'Key_ToDoList': 'Key',
      'Key_ClearGrab': 'Key',
      'Key_Close': 'Key',
      'Key_Copy': 'Key',
      'Key_Cut': 'Key',
      'Key_Display': 'Key',
      'Key_DOS': 'Key',
      'Key_Documents': 'Key',
      'Key_Excel': 'Key',
      'Key_Explorer': 'Key',
      'Key_Game': 'Key',
      'Key_Go': 'Key',
      'Key_iTouch': 'Key',
      'Key_LogOff': 'Key',
      'Key_Market': 'Key',
      'Key_Meeting': 'Key',
      'Key_MenuKB': 'Key',
      'Key_MenuPB': 'Key',
      'Key_MySites': 'Key',
      'Key_News': 'Key',
      'Key_OfficeHome': 'Key',
      'Key_Option': 'Key',
      'Key_Paste': 'Key',
      'Key_Phone': 'Key',
      'Key_Calendar': 'Key',
      'Key_Reply': 'Key',
      'Key_Reload': 'Key',
      'Key_RotateWindows': 'Key',
      'Key_RotationPB': 'Key',
      'Key_RotationKB': 'Key',
      'Key_Save': 'Key',
      'Key_Send': 'Key',
      'Key_Spell': 'Key',
      'Key_SplitScreen': 'Key',
      'Key_Support': 'Key',
      'Key_TaskPane': 'Key',
      'Key_Terminal': 'Key',
      'Key_Tools': 'Key',
      'Key_Travel': 'Key',
      'Key_Video': 'Key',
      'Key_Word': 'Key',
      'Key_Xfer': 'Key',
      'Key_ZoomIn': 'Key',
      'Key_ZoomOut': 'Key',
      'Key_Away': 'Key',
      'Key_Messenger': 'Key',
      'Key_WebCam': 'Key',
      'Key_MailForward': 'Key',
      'Key_Pictures': 'Key',
      'Key_Music': 'Key',
      'Key_Battery': 'Key',
      'Key_Bluetooth': 'Key',
      'Key_WLAN': 'Key',
      'Key_UWB': 'Key',
      'Key_AudioForward': 'Key',
      'Key_AudioRepeat': 'Key',
      'Key_AudioRandomPlay': 'Key',
      'Key_Subtitle': 'Key',
      'Key_AudioCycleTrack': 'Key',
      'Key_Time': 'Key',
      'Key_Hibernate': 'Key',
      'Key_View': 'Key',
      'Key_TopMenu': 'Key',
      'Key_PowerDown': 'Key',
      'Key_Suspend': 'Key',
      'Key_ContrastAdjust': 'Key',
      'Key_LaunchG': 'Key',
      'Key_LaunchH': 'Key',
      'Key_TouchpadToggle': 'Key',
      'Key_TouchpadOn': 'Key',
      'Key_TouchpadOff': 'Key',
      'Key_MicMute': 'Key',
      'Key_Red': 'Key',
      'Key_Green': 'Key',
      'Key_Yellow': 'Key',
      'Key_Blue': 'Key',
      'Key_ChannelUp': 'Key',
      'Key_ChannelDown': 'Key',
      'Key_Guide': 'Key',
      'Key_Info': 'Key',
      'Key_Settings': 'Key',
      'Key_MicVolumeUp': 'Key',
      'Key_MicVolumeDown': 'Key',
      'Key_Keyboard': 'Key',
      'Key_New': 'Key',
      'Key_Open': 'Key',
      'Key_Find': 'Key',
      'Key_Undo': 'Key',
      'Key_Redo': 'Key',
      'Key_MediaLast': 'Key',
      'Key_Select': 'Key',
      'Key_Yes': 'Key',
      'Key_No': 'Key',
      'Key_Cancel': 'Key',
      'Key_Printer': 'Key',
      'Key_Execute': 'Key',
      'Key_Sleep': 'Key',
      'Key_Play': 'Key',
      'Key_Zoom': 'Key',
      'Key_Exit': 'Key',
      'Key_Context1': 'Key',
      'Key_Context2': 'Key',
      'Key_Context3': 'Key',
      'Key_Context4': 'Key',
      'Key_Call': 'Key',
      'Key_Hangup': 'Key',
      'Key_Flip': 'Key',
      'Key_ToggleCallHangup': 'Key',
      'Key_VoiceDial': 'Key',
      'Key_LastNumberRedial': 'Key',
      'Key_Camera': 'Key',
      'Key_CameraFocus': 'Key',
      'Key_unknown': 'Key',
      'NoModifier': 'KeyboardModifier',
      'ShiftModifier': 'KeyboardModifier',
      'ControlModifier': 'KeyboardModifier',
      'AltModifier': 'KeyboardModifier',
      'MetaModifier': 'KeyboardModifier',
      'KeypadModifier': 'KeyboardModifier',
      'GroupSwitchModifier': 'KeyboardModifier',
      'KeyboardModifierMask': 'KeyboardModifier',
      'LeftToRight': 'LayoutDirection',
      'RightToLeft': 'LayoutDirection',
      'LayoutDirectionAuto': 'LayoutDirection',
      'MaskInColor': 'MaskMode',
      'MaskOutColor': 'MaskMode',
      'MatchExactly': 'MatchFlag',
      'MatchContains': 'MatchFlag',
      'MatchStartsWith': 'MatchFlag',
      'MatchEndsWith': 'MatchFlag',
      'MatchRegularExpression': 'MatchFlag',
      'MatchWildcard': 'MatchFlag',
      'MatchFixedString': 'MatchFlag',
      'MatchTypeMask': 'MatchFlag',
      'MatchCaseSensitive': 'MatchFlag',
      'MatchWrap': 'MatchFlag',
      'MatchRecursive': 'MatchFlag',
      'META': 'Modifier',
      'SHIFT': 'Modifier',
      'CTRL': 'Modifier',
      'ALT': 'Modifier',
      'MODIFIER_MASK': 'Modifier',
      'NoButton': 'MouseButton',
      'LeftButton': 'MouseButton',
      'RightButton': 'MouseButton',
      'MiddleButton': 'MouseButton',
      'BackButton': 'MouseButton',
      'XButton1': 'MouseButton',
      'ExtraButton1': 'MouseButton',
      'ForwardButton': 'MouseButton',
      'XButton2': 'MouseButton',
      'ExtraButton2': 'MouseButton',
      'TaskButton': 'MouseButton',
      'ExtraButton3': 'MouseButton',
      'ExtraButton4': 'MouseButton',
      'ExtraButton5': 'MouseButton',
      'ExtraButton6': 'MouseButton',
      'ExtraButton7': 'MouseButton',
      'ExtraButton8': 'MouseButton',
      'ExtraButton9': 'MouseButton',
      'ExtraButton10': 'MouseButton',
      'ExtraButton11': 'MouseButton',
      'ExtraButton12': 'MouseButton',
      'ExtraButton13': 'MouseButton',
      'ExtraButton14': 'MouseButton',
      'ExtraButton15': 'MouseButton',
      'ExtraButton16': 'MouseButton',
      'ExtraButton17': 'MouseButton',
      'ExtraButton18': 'MouseButton',
      'ExtraButton19': 'MouseButton',
      'ExtraButton20': 'MouseButton',
      'ExtraButton21': 'MouseButton',
      'ExtraButton22': 'MouseButton',
      'ExtraButton23': 'MouseButton',
      'ExtraButton24': 'MouseButton',
      'AllButtons': 'MouseButton',
      'MaxMouseButton': 'MouseButton',
      'MouseButtonMask': 'MouseButton',
      'NoMouseEventFlag': 'MouseEventFlag',
      'MouseEventCreatedDoubleClick': 'MouseEventFlag',
      'MouseEventFlagMask': 'MouseEventFlag',
      'MouseEventNotSynthesized': 'MouseEventSource',
      'MouseEventSynthesizedBySystem': 'MouseEventSource',
      'MouseEventSynthesizedByQt': 'MouseEventSource',
      'MouseEventSynthesizedByApplication': 'MouseEventSource',
      'BeginNativeGesture': 'NativeGestureType',
      'EndNativeGesture': 'NativeGestureType',
      'PanNativeGesture': 'NativeGestureType',
      'ZoomNativeGesture': 'NativeGestureType',
      'SmartZoomNativeGesture': 'NativeGestureType',
      'RotateNativeGesture': 'NativeGestureType',
      'SwipeNativeGesture': 'NativeGestureType',
      'NavigationModeNone': 'NavigationMode',
      'NavigationModeKeypadTabOrder': 'NavigationMode',
      'NavigationModeKeypadDirectional': 'NavigationMode',
      'NavigationModeCursorAuto': 'NavigationMode',
      'NavigationModeCursorForceVisible': 'NavigationMode',
      'Horizontal': 'Orientation',
      'Vertical': 'Orientation',
      'FlatCap': 'PenCapStyle',
      'SquareCap': 'PenCapStyle',
      'RoundCap': 'PenCapStyle',
      'MPenCapStyle': 'PenCapStyle',
      'MiterJoin': 'PenJoinStyle',
      'BevelJoin': 'PenJoinStyle',
      'RoundJoin': 'PenJoinStyle',
      'SvgMiterJoin': 'PenJoinStyle',
      'MPenJoinStyle': 'PenJoinStyle',
      'NoPen': 'PenStyle',
      'SolidLine': 'PenStyle',
      'DashLine': 'PenStyle',
      'DotLine': 'PenStyle',
      'DashDotLine': 'PenStyle',
      'DashDotDotLine': 'PenStyle',
      'CustomDashLine': 'PenStyle',
      'MPenStyle': 'PenStyle',
      'ReturnByValue': 'ReturnByValueConstant',
      'PrimaryOrientation': 'ScreenOrientation',
      'PortraitOrientation': 'ScreenOrientation',
      'LandscapeOrientation': 'ScreenOrientation',
      'InvertedPortraitOrientation': 'ScreenOrientation',
      'InvertedLandscapeOrientation': 'ScreenOrientation',
      'ScrollBarAsNeeded': 'ScrollBarPolicy',
      'ScrollBarAlwaysOff': 'ScrollBarPolicy',
      'ScrollBarAlwaysOn': 'ScrollBarPolicy',
      'NoScrollPhase': 'ScrollPhase',
      'ScrollBegin': 'ScrollPhase',
      'ScrollUpdate': 'ScrollPhase',
      'ScrollEnd': 'ScrollPhase',
      'ScrollMomentum': 'ScrollPhase',
      'WidgetShortcut': 'ShortcutContext',
      'WindowShortcut': 'ShortcutContext',
      'ApplicationShortcut': 'ShortcutContext',
      'WidgetWithChildrenShortcut': 'ShortcutContext',
      'MinimumSize': 'SizeHint',
      'PreferredSize': 'SizeHint',
      'MaximumSize': 'SizeHint',
      'MinimumDescent': 'SizeHint',
      'NSizeHints': 'SizeHint',
      'AbsoluteSize': 'SizeMode',
      'RelativeSize': 'SizeMode',
      'AscendingOrder': 'SortOrder',
      'DescendingOrder': 'SortOrder',
      'KeepEmptyParts': 'SplitBehaviorFlags',
      'SkipEmptyParts': 'SplitBehaviorFlags',
      'NoTabFocus': 'TabFocusBehavior',
      'TabFocusTextControls': 'TabFocusBehavior',
      'TabFocusListControls': 'TabFocusBehavior',
      'TabFocusAllControls': 'TabFocusBehavior',
      'ElideLeft': 'TextElideMode',
      'ElideRight': 'TextElideMode',
      'ElideMiddle': 'TextElideMode',
      'ElideNone': 'TextElideMode',
      'TextSingleLine': 'TextFlag',
      'TextDontClip': 'TextFlag',
      'TextExpandTabs': 'TextFlag',
      'TextShowMnemonic': 'TextFlag',
      'TextWordWrap': 'TextFlag',
      'TextWrapAnywhere': 'TextFlag',
      'TextDontPrint': 'TextFlag',
      'TextIncludeTrailingSpaces': 'TextFlag',
      'TextHideMnemonic': 'TextFlag',
      'TextJustificationForced': 'TextFlag',
      'TextForceLeftToRight': 'TextFlag',
      'TextForceRightToLeft': 'TextFlag',
      'TextLongestVariant': 'TextFlag',
      'PlainText': 'TextFormat',
      'RichText': 'TextFormat',
      'AutoText': 'TextFormat',
      'MarkdownText': 'TextFormat',
      'NoTextInteraction': 'TextInteractionFlag',
      'TextSelectableByMouse': 'TextInteractionFlag',
      'TextSelectableByKeyboard': 'TextInteractionFlag',
      'LinksAccessibleByMouse': 'TextInteractionFlag',
      'LinksAccessibleByKeyboard': 'TextInteractionFlag',
      'TextEditable': 'TextInteractionFlag',
      'TextEditorInteraction': 'TextInteractionFlag',
      'TextBrowserInteraction': 'TextInteractionFlag',
      'StretchTile': 'TileRule',
      'RepeatTile': 'TileRule',
      'RoundTile': 'TileRule',
      'LocalTime': 'TimeSpec',
      'UTC': 'TimeSpec',
      'OffsetFromUTC': 'TimeSpec',
      'TimeZone': 'TimeSpec',
      'PreciseTimer': 'TimerType',
      'CoarseTimer': 'TimerType',
      'VeryCoarseTimer': 'TimerType',
      'LeftToolBarArea': 'ToolBarArea',
      'RightToolBarArea': 'ToolBarArea',
      'TopToolBarArea': 'ToolBarArea',
      'BottomToolBarArea': 'ToolBarArea',
      'ToolBarArea_Mask': 'ToolBarArea',
      'AllToolBarAreas': 'ToolBarArea',
      'NoToolBarArea': 'ToolBarArea',
      'NToolBarAreas': 'ToolBarAreaSizes',
      'ToolButtonIconOnly': 'ToolButtonStyle',
      'ToolButtonTextOnly': 'ToolButtonStyle',
      'ToolButtonTextBesideIcon': 'ToolButtonStyle',
      'ToolButtonTextUnderIcon': 'ToolButtonStyle',
      'ToolButtonFollowStyle': 'ToolButtonStyle',
      'TouchPointUnknownState': 'TouchPointState',
      'TouchPointPressed': 'TouchPointState',
      'TouchPointMoved': 'TouchPointState',
      'TouchPointStationary': 'TouchPointState',
      'TouchPointReleased': 'TouchPointState',
      'FastTransformation': 'TransformationMode',
      'SmoothTransformation': 'TransformationMode',
      'UI_General': 'UIEffect',
      'UI_AnimateMenu': 'UIEffect',
      'UI_FadeMenu': 'UIEffect',
      'UI_AnimateCombo': 'UIEffect',
      'UI_AnimateTooltip': 'UIEffect',
      'UI_FadeTooltip': 'UIEffect',
      'UI_AnimateToolBox': 'UIEffect',
      'WhiteSpaceNormal': 'WhiteSpaceMode',
      'WhiteSpacePre': 'WhiteSpaceMode',
      'WhiteSpaceNoWrap': 'WhiteSpaceMode',
      'WhiteSpaceModeUndefined': 'WhiteSpaceMode',
      'WA_Disabled': 'WidgetAttribute',
      'WA_UnderMouse': 'WidgetAttribute',
      'WA_MouseTracking': 'WidgetAttribute',
      'WA_OpaquePaintEvent': 'WidgetAttribute',
      'WA_StaticContents': 'WidgetAttribute',
      'WA_LaidOut': 'WidgetAttribute',
      'WA_PaintOnScreen': 'WidgetAttribute',
      'WA_NoSystemBackground': 'WidgetAttribute',
      'WA_UpdatesDisabled': 'WidgetAttribute',
      'WA_Mapped': 'WidgetAttribute',
      'WA_InputMethodEnabled': 'WidgetAttribute',
      'WA_WState_Visible': 'WidgetAttribute',
      'WA_WState_Hidden': 'WidgetAttribute',
      'WA_ForceDisabled': 'WidgetAttribute',
      'WA_KeyCompression': 'WidgetAttribute',
      'WA_PendingMoveEvent': 'WidgetAttribute',
      'WA_PendingResizeEvent': 'WidgetAttribute',
      'WA_SetPalette': 'WidgetAttribute',
      'WA_SetFont': 'WidgetAttribute',
      'WA_SetCursor': 'WidgetAttribute',
      'WA_NoChildEventsFromChildren': 'WidgetAttribute',
      'WA_WindowModified': 'WidgetAttribute',
      'WA_Resized': 'WidgetAttribute',
      'WA_Moved': 'WidgetAttribute',
      'WA_PendingUpdate': 'WidgetAttribute',
      'WA_InvalidSize': 'WidgetAttribute',
      'WA_CustomWhatsThis': 'WidgetAttribute',
      'WA_LayoutOnEntireRect': 'WidgetAttribute',
      'WA_OutsideWSRange': 'WidgetAttribute',
      'WA_GrabbedShortcut': 'WidgetAttribute',
      'WA_TransparentForMouseEvents': 'WidgetAttribute',
      'WA_PaintUnclipped': 'WidgetAttribute',
      'WA_SetWindowIcon': 'WidgetAttribute',
      'WA_NoMouseReplay': 'WidgetAttribute',
      'WA_DeleteOnClose': 'WidgetAttribute',
      'WA_RightToLeft': 'WidgetAttribute',
      'WA_SetLayoutDirection': 'WidgetAttribute',
      'WA_NoChildEventsForParent': 'WidgetAttribute',
      'WA_ForceUpdatesDisabled': 'WidgetAttribute',
      'WA_WState_Created': 'WidgetAttribute',
      'WA_WState_CompressKeys': 'WidgetAttribute',
      'WA_WState_InPaintEvent': 'WidgetAttribute',
      'WA_WState_Reparented': 'WidgetAttribute',
      'WA_WState_ConfigPending': 'WidgetAttribute',
      'WA_WState_Polished': 'WidgetAttribute',
      'WA_WState_OwnSizePolicy': 'WidgetAttribute',
      'WA_WState_ExplicitShowHide': 'WidgetAttribute',
      'WA_ShowModal': 'WidgetAttribute',
      'WA_MouseNoMask': 'WidgetAttribute',
      'WA_NoMousePropagation': 'WidgetAttribute',
      'WA_Hover': 'WidgetAttribute',
      'WA_InputMethodTransparent': 'WidgetAttribute',
      'WA_QuitOnClose': 'WidgetAttribute',
      'WA_KeyboardFocusChange': 'WidgetAttribute',
      'WA_AcceptDrops': 'WidgetAttribute',
      'WA_DropSiteRegistered': 'WidgetAttribute',
      'WA_WindowPropagation': 'WidgetAttribute',
      'WA_NoX11EventCompression': 'WidgetAttribute',
      'WA_TintedBackground': 'WidgetAttribute',
      'WA_X11OpenGLOverlay': 'WidgetAttribute',
      'WA_AlwaysShowToolTips': 'WidgetAttribute',
      'WA_MacOpaqueSizeGrip': 'WidgetAttribute',
      'WA_SetStyle': 'WidgetAttribute',
      'WA_SetLocale': 'WidgetAttribute',
      'WA_MacShowFocusRect': 'WidgetAttribute',
      'WA_MacNormalSize': 'WidgetAttribute',
      'WA_MacSmallSize': 'WidgetAttribute',
      'WA_MacMiniSize': 'WidgetAttribute',
      'WA_LayoutUsesWidgetRect': 'WidgetAttribute',
      'WA_StyledBackground': 'WidgetAttribute',
      'WA_CanHostQMdiSubWindowTitleBar': 'WidgetAttribute',
      'WA_MacAlwaysShowToolWindow': 'WidgetAttribute',
      'WA_StyleSheet': 'WidgetAttribute',
      'WA_ShowWithoutActivating': 'WidgetAttribute',
      'WA_X11BypassTransientForHint': 'WidgetAttribute',
      'WA_NativeWindow': 'WidgetAttribute',
      'WA_DontCreateNativeAncestors': 'WidgetAttribute',
      'WA_DontShowOnScreen': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeDesktop': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeDock': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeToolBar': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeMenu': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeUtility': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeSplash': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeDialog': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeDropDownMenu': 'WidgetAttribute',
      'WA_X11NetWmWindowTypePopupMenu': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeToolTip': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeNotification': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeCombo': 'WidgetAttribute',
      'WA_X11NetWmWindowTypeDND': 'WidgetAttribute',
      'WA_SetWindowModality': 'WidgetAttribute',
      'WA_WState_WindowOpacitySet': 'WidgetAttribute',
      'WA_TranslucentBackground': 'WidgetAttribute',
      'WA_AcceptTouchEvents': 'WidgetAttribute',
      'WA_WState_AcceptedTouchBeginEvent': 'WidgetAttribute',
      'WA_TouchPadAcceptSingleTouchEvents': 'WidgetAttribute',
      'WA_X11DoNotAcceptFocus': 'WidgetAttribute',
      'WA_AlwaysStackOnTop': 'WidgetAttribute',
      'WA_TabletTracking': 'WidgetAttribute',
      'WA_ContentsMarginsRespectsSafeArea': 'WidgetAttribute',
      'WA_StyleSheetTarget': 'WidgetAttribute',
      'WA_AttributeCount': 'WidgetAttribute',
      'NoSection': 'WindowFrameSection',
      'LeftSection': 'WindowFrameSection',
      'TopLeftSection': 'WindowFrameSection',
      'TopSection': 'WindowFrameSection',
      'TopRightSection': 'WindowFrameSection',
      'RightSection': 'WindowFrameSection',
      'BottomRightSection': 'WindowFrameSection',
      'BottomSection': 'WindowFrameSection',
      'BottomLeftSection': 'WindowFrameSection',
      'TitleBarArea': 'WindowFrameSection',
      'NonModal': 'WindowModality',
      'WindowModal': 'WindowModality',
      'ApplicationModal': 'WindowModality',
      'WindowNoState': 'WindowState',
      'WindowMinimized': 'WindowState',
      'WindowMaximized': 'WindowState',
      'WindowFullScreen': 'WindowState',
      'WindowActive': 'WindowState',
      'Widget': 'WindowType',
      'Window': 'WindowType',
      'Dialog': 'WindowType',
      'Sheet': 'WindowType',
      'Drawer': 'WindowType',
      'Popup': 'WindowType',
      'Tool': 'WindowType',
      'ToolTip': 'WindowType',
      'SplashScreen': 'WindowType',
      'Desktop': 'WindowType',
      'SubWindow': 'WindowType',
      'ForeignWindow': 'WindowType',
      'CoverWindow': 'WindowType',
      'WindowType_Mask': 'WindowType',
      'MSWindowsFixedSizeDialogHint': 'WindowType',
      'MSWindowsOwnDC': 'WindowType',
      'BypassWindowManagerHint': 'WindowType',
      'X11BypassWindowManagerHint': 'WindowType',
      'FramelessWindowHint': 'WindowType',
      'WindowTitleHint': 'WindowType',
      'WindowSystemMenuHint': 'WindowType',
      'WindowMinimizeButtonHint': 'WindowType',
      'WindowMaximizeButtonHint': 'WindowType',
      'WindowMinMaxButtonsHint': 'WindowType',
      'WindowContextHelpButtonHint': 'WindowType',
      'WindowShadeButtonHint': 'WindowType',
      'WindowStaysOnTopHint': 'WindowType',
      'WindowTransparentForInput': 'WindowType',
      'WindowOverridesSystemGestures': 'WindowType',
      'WindowDoesNotAcceptFocus': 'WindowType',
      'MaximizeUsingFullscreenGeometryHint': 'WindowType',
      'ExpandedClientAreaHint': 'WindowType',
      'NoTitleBarBackgroundHint': 'WindowType',
      'CustomizeWindowHint': 'WindowType',
      'WindowStaysOnBottomHint': 'WindowType',
      'WindowCloseButtonHint': 'WindowType',
      'MacWindowToolBarButtonHint': 'WindowType',
      'BypassGraphicsProxyWidget': 'WindowType',
      'NoDropShadowWindowHint': 'WindowType',
      'WindowFullscreenButtonHint': 'WindowType',
      'Uninitialized': 'Initialization',
  }
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {
      ('_disambiguated_t', 'Disambiguated_t'): 'Qt.Disambiguated_t',
      ('_partial_ordering', 'partial_ordering'): 'Qt.partial_ordering',
      ('_strong_ordering', 'strong_ordering'): 'Qt.strong_ordering',
      ('_weak_ordering', 'weak_ordering'): 'Qt.weak_ordering',
  }


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtCore.Qt import Disambiguated_t'. Python calls this for
    a name the package does not hold yet. A class is brought in with its
    file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
