//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now stands under the
//  condition Qt builds this module under (macOS and Windows only, as
//  quickcontrols/CMakeLists.txt says), as the module and its global header
//  are not there on Linux. Edited by hand on 2026-11-30: for macOS, where
//  Qt's library exports nothing of the QQC2 style classes, the whole of Qt's
//  qqc2qstyleoption.cpp is taken, with moc's code, after the includes: the
//  one definition of each of its functions in the target file. Kept as it is
//  when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Taken by hand on 2026-11-30: the whole of ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp,
//  as Qt wrote it, its includes of its own folder made the part's
//  private ones and moc's code (Qt 6.12.0) put where it includes it.
//  Nothing is made inline: this is the one definition of each function
//  in the target file, which the other ritual files of the part call.
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#include <QtGui/6.12.0/QtGui/private/qguiapplication_p.h>

#include <QtCore/qdebug.h>
#include <QtCore/qmath.h>

QT_BEGIN_NAMESPACE

namespace QQC2 {

QStyleOption::QStyleOption(int version, int type)
    : version(version), type(type), state(QStyle::State_None),
      direction(QGuiApplication::layoutDirection()), fontMetrics(QFont()),
      styleObject(nullptr), control(nullptr), window(nullptr)
{
}

/*!
    \internal
    Destroys this style option object.
*/
QStyleOption::~QStyleOption()
{
}

/*!
    \internal
   Constructs a copy of \a other.
*/
QStyleOption::QStyleOption(const QStyleOption &other)
    : version(Version), type(Type), state(other.state),
      direction(other.direction), rect(other.rect), fontMetrics(other.fontMetrics),
      palette(other.palette), styleObject(other.styleObject),
      control(other.control), window(other.window)
{
}

/*!
    \internal
    Assign \a other to this QStyleOption.
*/
QStyleOption &QStyleOption::operator=(const QStyleOption &other)
{
    control = other.control;
    window = other.window;
    state = other.state;
    direction = other.direction;
    rect = other.rect;
    fontMetrics = other.fontMetrics;
    palette = other.palette;
    styleObject = other.styleObject;
    return *this;
}

/*!
    \internal
    Constructs a QStyleOptionFocusRect, initializing the members
    variables to their default values.
*/
QStyleOptionFocusRect::QStyleOptionFocusRect()
    : QStyleOption(Version, SO_FocusRect)
{
    state |= QStyle::State_KeyboardFocusChange; // assume we had one, will be corrected in initFrom()
}

/*!
    \internal
*/
QStyleOptionFocusRect::QStyleOptionFocusRect(int versionIn)
    : QStyleOption(versionIn, SO_FocusRect)
{
    state |= QStyle::State_KeyboardFocusChange;  // assume we had one, will be corrected in initFrom()
}

/*!
    \internal
    Constructs a QStyleOptionFrame, initializing the members
    variables to their default values.
*/
QStyleOptionFrame::QStyleOptionFrame()
    : QStyleOption(Version, SO_Frame), lineWidth(0), midLineWidth(0),
      features(None), frameShape(NoFrame)
{
}

/*!
    \internal
*/
QStyleOptionFrame::QStyleOptionFrame(int versionIn)
    : QStyleOption(versionIn, SO_Frame), lineWidth(0), midLineWidth(0),
      features(None)
{
}

/*!
    \internal
    Constructs a QStyleOptionGroupBox, initializing the members
    variables to their default values.
*/
QStyleOptionGroupBox::QStyleOptionGroupBox()
    : QStyleOptionComplex(Version, Type), features(QStyleOptionFrame::None),
      textAlignment(Qt::AlignLeft), lineWidth(0), midLineWidth(0)
{
}

QStyleOptionGroupBox::QStyleOptionGroupBox(int versionIn)
    : QStyleOptionComplex(versionIn, Type), features(QStyleOptionFrame::None),
      textAlignment(Qt::AlignLeft), lineWidth(0), midLineWidth(0)
{
}

/*!
    \internal
    Constructs a QStyleOptionHeader, initializing the members
    variables to their default values.
*/
QStyleOptionHeader::QStyleOptionHeader()
    : QStyleOption(QStyleOptionHeader::Version, SO_Header),
      section(0), textAlignment(Qt::AlignLeft), iconAlignment(Qt::AlignLeft),
      position(QStyleOptionHeader::Beginning),
      selectedPosition(QStyleOptionHeader::NotAdjacent), sortIndicator(None),
      orientation(Qt::Horizontal)
{
}

/*!
    \internal
*/
QStyleOptionHeader::QStyleOptionHeader(int versionIn)
    : QStyleOption(versionIn, SO_Header),
      section(0), textAlignment(Qt::AlignLeft), iconAlignment(Qt::AlignLeft),
      position(QStyleOptionHeader::Beginning),
      selectedPosition(QStyleOptionHeader::NotAdjacent), sortIndicator(None),
      orientation(Qt::Horizontal)
{
}

/*!
    \internal
    Constructs a QStyleOptionButton, initializing the members
    variables to their default values.
*/
QStyleOptionButton::QStyleOptionButton()
    : QStyleOption(QStyleOptionButton::Version, SO_Button), features(None)
{
}

/*!
    \internal
*/
QStyleOptionButton::QStyleOptionButton(int versionIn)
    : QStyleOption(versionIn, SO_Button), features(None)
{
}

/*!
    \internal
    Constructs a QStyleOptionToolBar, initializing the members
    variables to their default values.
*/
QStyleOptionToolBar::QStyleOptionToolBar()
    : QStyleOption(Version, SO_ToolBar), positionOfLine(OnlyOne), positionWithinLine(OnlyOne),
      toolBarArea(Qt::TopToolBarArea), features(None), lineWidth(0), midLineWidth(0)
{
}

/*!
    \internal

    Constructs a copy of the \a other style option.
*/
QStyleOptionToolBar::QStyleOptionToolBar(int versionIn)
: QStyleOption(versionIn, SO_ToolBar), positionOfLine(OnlyOne), positionWithinLine(OnlyOne),
  toolBarArea(Qt::TopToolBarArea), features(None), lineWidth(0), midLineWidth(0)
{

}

/*!
    \internal
    Constructs a QStyleOptionTab object, initializing the members
    variables to their default values.
*/
QStyleOptionTab::QStyleOptionTab()
    : QStyleOption(QStyleOptionTab::Version, SO_Tab),
      row(0),
      position(Beginning),
      selectedPosition(NotAdjacent), cornerWidgets(QStyleOptionTab::NoCornerWidgets),
      documentMode(false),
      features(QStyleOptionTab::None)
{
}

QStyleOptionTab::QStyleOptionTab(int versionIn)
    : QStyleOption(versionIn, SO_Tab),
      row(0),
      position(Beginning),
      selectedPosition(NotAdjacent), cornerWidgets(QStyleOptionTab::NoCornerWidgets),
      documentMode(false),
      features(QStyleOptionTab::None)
{
}

/*!
    \internal
    Constructs a QStyleOptionTabV4 object, initializing the members
    variables to their default values.
 */
QStyleOptionTabV4::QStyleOptionTabV4() : QStyleOptionTab(QStyleOptionTabV4::Version)
{
}

/*!
    \internal
    Constructs a QStyleOptionProgressBar, initializing the members
    variables to their default values.
*/
QStyleOptionProgressBar::QStyleOptionProgressBar()
    : QStyleOption(QStyleOptionProgressBar::Version, SO_ProgressBar),
      minimum(0), maximum(0), progress(0), textAlignment(Qt::AlignLeft), textVisible(false),
      invertedAppearance(false), bottomToTop(false)
{
}

QStyleOptionProgressBar::QStyleOptionProgressBar(int versionIn)
    : QStyleOption(versionIn, SO_ProgressBar),
      minimum(0), maximum(0), progress(0), textAlignment(Qt::AlignLeft), textVisible(false),
      invertedAppearance(false), bottomToTop(false)
{
}

/*!
    \internal
    Constructs a QStyleOptionMenuItem, initializing the members
    variables to their default values.
*/
QStyleOptionMenuItem::QStyleOptionMenuItem()
    : QStyleOption(QStyleOptionMenuItem::Version, SO_MenuItem), menuItemType(Normal),
      checkType(NotCheckable), checked(false), menuHasCheckableItems(true), maxIconWidth(0), tabWidth(0)
{
}

/*!
    \internal
*/
QStyleOptionMenuItem::QStyleOptionMenuItem(int versionIn)
    : QStyleOption(versionIn, SO_MenuItem), menuItemType(Normal),
      checkType(NotCheckable), checked(false), menuHasCheckableItems(true), maxIconWidth(0), tabWidth(0)
{
}

/*!
    \internal
    Constructs a QStyleOptionComplex of the specified \a type and \a
    version, initializing the member variables to their default
    values. This constructor is usually called by subclasses.
*/
QStyleOptionComplex::QStyleOptionComplex(int versionIn, int typeIn)
    : QStyleOption(versionIn, typeIn), subControls(QStyle::SC_All), activeSubControls(QStyle::SC_None)
{
}


/*!
    \internal
    Constructs a QStyleOptionSlider, initializing the members
    variables to their default values.
*/
QStyleOptionSlider::QStyleOptionSlider()
    : QStyleOptionComplex(Version, SO_Slider), orientation(Qt::Horizontal), minimum(0), maximum(0),
      tickPosition(NoTicks), tickInterval(0), upsideDown(false),
      sliderPosition(0), sliderValue(0), singleStep(0), pageStep(0), notchTarget(0.0),
      dialWrapping(false)
{
}

/*!
    \internal
*/
QStyleOptionSlider::QStyleOptionSlider(int versionIn)
    : QStyleOptionComplex(versionIn, SO_Slider), orientation(Qt::Horizontal), minimum(0), maximum(0),
      tickPosition(NoTicks), tickInterval(0), upsideDown(false),
      sliderPosition(0), sliderValue(0), singleStep(0), pageStep(0), notchTarget(0.0),
      dialWrapping(false)
{
}

/*!
    \internal
    Constructs a QStyleOptionSpinBox, initializing the members
    variables to their default values.
*/
QStyleOptionSpinBox::QStyleOptionSpinBox()
    : QStyleOptionComplex(Version, SO_SpinBox), buttonSymbols(UpDownArrows),
      stepEnabled(StepNone), frame(false)
{
}

/*!
    \internal
*/
QStyleOptionSpinBox::QStyleOptionSpinBox(int versionIn)
    : QStyleOptionComplex(versionIn, SO_SpinBox), buttonSymbols(UpDownArrows),
      stepEnabled(StepNone), frame(false)
{
}

/*!
    \internal
    Constructs a QStyleOptionDockWidget, initializing the member
    variables to their default values.
*/
QStyleOptionDockWidget::QStyleOptionDockWidget()
    : QStyleOption(Version, SO_DockWidget), closable(false),
      movable(false), floatable(false), verticalTitleBar(false)
{
}

/*!
    \internal
*/
QStyleOptionDockWidget::QStyleOptionDockWidget(int versionIn)
    : QStyleOption(versionIn, SO_DockWidget), closable(false),
      movable(false), floatable(false), verticalTitleBar(false)
{
}

/*!
    \internal
    Constructs a QStyleOptionToolButton, initializing the members
    variables to their default values.
*/
QStyleOptionToolButton::QStyleOptionToolButton()
    : QStyleOptionComplex(Version, SO_ToolButton), features(None), arrowType(Qt::DownArrow)
    , toolButtonStyle(Qt::ToolButtonIconOnly)
{
}

QStyleOptionToolButton::QStyleOptionToolButton(int versionIn)
    : QStyleOptionComplex(versionIn, SO_ToolButton), features(None), arrowType(Qt::DownArrow)
    , toolButtonStyle(Qt::ToolButtonIconOnly)

{
}

/*!
    \internal
    Creates a QStyleOptionComboBox, initializing the members variables
    to their default values.
*/
QStyleOptionComboBox::QStyleOptionComboBox()
    : QStyleOptionComplex(Version, SO_ComboBox), editable(false), frame(true)
{
}

QStyleOptionComboBox::QStyleOptionComboBox(int versionIn)
    : QStyleOptionComplex(versionIn, SO_ComboBox), editable(false), frame(true)
{
}

/*!
    \internal
    Creates a QStyleOptionSearchField, initializing the members variables
    to their default values.
*/
QStyleOptionSearchField::QStyleOptionSearchField()
    : QStyleOptionComplex(Version, SO_SearchField), frame(true)
{
}

QStyleOptionSearchField::QStyleOptionSearchField(int versionIn)
    : QStyleOptionComplex(versionIn, SO_SearchField), frame(true)
{
}

/*!
    \internal
    Creates a QStyleOptionToolBox, initializing the members variables
    to their default values.
*/
QStyleOptionToolBox::QStyleOptionToolBox()
    : QStyleOption(Version, SO_ToolBox), position(Beginning), selectedPosition(NotAdjacent)
{
}

QStyleOptionToolBox::QStyleOptionToolBox(int versionIn)
    : QStyleOption(versionIn, SO_ToolBox), position(Beginning), selectedPosition(NotAdjacent)
{
}


/*!
    \internal
    Creates a QStyleOptionRubberBand, initializing the members
    variables to their default values.
*/
QStyleOptionRubberBand::QStyleOptionRubberBand()
    : QStyleOption(Version, SO_RubberBand), opaque(false), shape(Line)
{
}

QStyleOptionRubberBand::QStyleOptionRubberBand(int versionIn)
    : QStyleOption(versionIn, SO_RubberBand), opaque(false)
{
}

/*!
    \internal
    Constructs a QStyleOptionTitleBar, initializing the members
    variables to their default values.
*/
QStyleOptionTitleBar::QStyleOptionTitleBar()
    : QStyleOptionComplex(Version, SO_TitleBar), titleBarState(0)
{
}

QStyleOptionTitleBar::QStyleOptionTitleBar(int versionIn)
    : QStyleOptionComplex(versionIn, SO_TitleBar), titleBarState(0)
{
}

#if QT_CONFIG(quick_itemview)
/*!
    \internal
    Constructs a QStyleOptionViewItem, initializing the members
    variables to their default values.
*/
QStyleOptionViewItem::QStyleOptionViewItem()
    : QStyleOption(Version, SO_ViewItem),
      displayAlignment(Qt::AlignLeft), decorationAlignment(Qt::AlignLeft),
      textElideMode(Qt::ElideMiddle), decorationPosition(Left),
      showDecorationSelected(false), features(None),
      checkState(Qt::Unchecked), viewItemPosition(QStyleOptionViewItem::Invalid)
{
}

QStyleOptionViewItem::QStyleOptionViewItem(int versionIn)
    : QStyleOption(versionIn, SO_ViewItem),
      displayAlignment(Qt::AlignLeft), decorationAlignment(Qt::AlignLeft),
      textElideMode(Qt::ElideMiddle), decorationPosition(Left),
      showDecorationSelected(false), features(None),
      checkState(Qt::Unchecked), viewItemPosition(QStyleOptionViewItem::Invalid)
{
}
#endif // QT_CONFIG(quick_itemview)

/*!
    \internal
    Constructs a QStyleOptionTabWidgetFrame, initializing the members
    variables to their default values.
*/
QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame()
    : QStyleOption(Version, SO_TabWidgetFrame), lineWidth(0), midLineWidth(0), shape(QStyleOptionTab::RoundedNorth)
{
}

QStyleOptionTabWidgetFrame::QStyleOptionTabWidgetFrame(int versionIn)
    : QStyleOption(versionIn, SO_TabWidgetFrame), lineWidth(0), midLineWidth(0)
{
}

/*!
    \internal
    Construct a QStyleOptionTabBarBase, initializing the members
    vaiables to their default values.
*/
QStyleOptionTabBarBase::QStyleOptionTabBarBase()
    : QStyleOption(Version, SO_TabBarBase), documentMode(false), shape(QStyleOptionTab::RoundedNorth)
{
}

QStyleOptionTabBarBase::QStyleOptionTabBarBase(int versionIn)
    : QStyleOption(versionIn, SO_TabBarBase), documentMode(false)
{
}

/*!
    \internal
    Constructs a QStyleOptionSizeGrip.
*/
QStyleOptionSizeGrip::QStyleOptionSizeGrip()
    : QStyleOptionComplex(Version, Type), corner(Qt::BottomRightCorner)
{
}

QStyleOptionSizeGrip::QStyleOptionSizeGrip(int versionIn)
    : QStyleOptionComplex(versionIn, Type), corner(Qt::BottomRightCorner)
{
}

/*!
    \internal
    Constructs a QStyleOptionGraphicsItem.
*/
QStyleOptionGraphicsItem::QStyleOptionGraphicsItem()
    : QStyleOption(Version, Type), levelOfDetail(1)
{
}

QStyleOptionGraphicsItem::QStyleOptionGraphicsItem(int versionIn)
    : QStyleOption(versionIn, Type), levelOfDetail(1)
{
}

/*!
    \internal

    Returns the level of detail from the \a worldTransform.

    Its value represents the maximum value of the height and
    width of a unity rectangle, mapped using the \a worldTransform
    of the painter used to draw the item. By default, if no
    transformations are applied, its value is 1. If zoomed out 1:2, the level
    of detail will be 0.5, and if zoomed in 2:1, its value is 2.

    \sa QGraphicsScene::minimumRenderSize()
*/
qreal QStyleOptionGraphicsItem::levelOfDetailFromTransform(const QTransform &worldTransform)
{
    if (worldTransform.type() <= QTransform::TxTranslate)
        return 1; // Translation only? The LOD is 1.

    // Two unit vectors.
    QLineF v1(0, 0, 1, 0);
    QLineF v2(0, 0, 0, 1);
    // LOD is the transformed area of a 1x1 rectangle.
    return qSqrt(worldTransform.map(v1).length() * worldTransform.map(v2).length());
}

/*!
    \internal
    Constructs a QStyleHintReturn with version \a version and type \a
    type.

    The version has no special meaning for QStyleHintReturn; it can be
    used by subclasses to distinguish between different version of
    the same hint type.

    \sa QStyleOption::version, QStyleOption::type
*/
QStyleHintReturn::QStyleHintReturn(int versionIn, int type)
    : version(versionIn), type(type)
{
}

/*!
    \internal
*/

QStyleHintReturn::~QStyleHintReturn()
{
}

/*!
    \internal
    Constructs a QStyleHintReturnMask. The member variables are
    initialized to default values.
*/
QStyleHintReturnMask::QStyleHintReturnMask() : QStyleHintReturn(Version, Type)
{
}

QStyleHintReturnMask::~QStyleHintReturnMask()
{
}

/*!
    \internal
    Constructs a QStyleHintReturnVariant. The member variables are
    initialized to default values.
*/
QStyleHintReturnVariant::QStyleHintReturnVariant() : QStyleHintReturn(Version, Type)
{
}

QStyleHintReturnVariant::~QStyleHintReturnVariant()
{
}

#if !defined(QT_NO_DEBUG_STREAM)
QDebug operator<<(QDebug debug, const QStyleOption::OptionType &optionType)
{
#if !defined(QT_NO_DEBUG)
    switch (optionType) {
    case QStyleOption::SO_Default:
        debug << "SO_Default"; break;
    case QStyleOption::SO_FocusRect:
        debug << "SO_FocusRect"; break;
    case QStyleOption::SO_Button:
        debug << "SO_Button"; break;
    case QStyleOption::SO_Tab:
        debug << "SO_Tab"; break;
    case QStyleOption::SO_MenuItem:
        debug << "SO_MenuItem"; break;
    case QStyleOption::SO_Frame:
        debug << "SO_Frame"; break;
    case QStyleOption::SO_ProgressBar:
        debug << "SO_ProgressBar"; break;
    case QStyleOption::SO_ToolBox:
        debug << "SO_ToolBox"; break;
    case QStyleOption::SO_Header:
        debug << "SO_Header"; break;
    case QStyleOption::SO_DockWidget:
        debug << "SO_DockWidget"; break;
    case QStyleOption::SO_ViewItem:
        debug << "SO_ViewItem"; break;
    case QStyleOption::SO_TabWidgetFrame:
        debug << "SO_TabWidgetFrame"; break;
    case QStyleOption::SO_TabBarBase:
        debug << "SO_TabBarBase"; break;
    case QStyleOption::SO_RubberBand:
        debug << "SO_RubberBand"; break;
    case QStyleOption::SO_Complex:
        debug << "SO_Complex"; break;
    case QStyleOption::SO_SearchField:
        debug << "SO_SearchField"; break;
    case QStyleOption::SO_Slider:
        debug << "SO_Slider"; break;
    case QStyleOption::SO_SpinBox:
        debug << "SO_SpinBox"; break;
    case QStyleOption::SO_ToolButton:
        debug << "SO_ToolButton"; break;
    case QStyleOption::SO_ComboBox:
        debug << "SO_ComboBox"; break;
    case QStyleOption::SO_TitleBar:
        debug << "SO_TitleBar"; break;
    case QStyleOption::SO_CustomBase:
        debug << "SO_CustomBase"; break;
    case QStyleOption::SO_GroupBox:
        debug << "SO_GroupBox"; break;
    case QStyleOption::SO_ToolBar:
        debug << "SO_ToolBar"; break;
    case QStyleOption::SO_ComplexCustomBase:
        debug << "SO_ComplexCustomBase"; break;
    case QStyleOption::SO_SizeGrip:
        debug << "SO_SizeGrip"; break;
    case QStyleOption::SO_GraphicsItem:
        debug << "SO_GraphicsItem"; break;
    }
#else
    Q_UNUSED(optionType);
#endif
    return debug;
}

QDebug operator<<(QDebug debug, const QStyleOption &option)
{
#if !defined(QT_NO_DEBUG)
    debug << "QStyleOption(";
    debug << QStyleOption::OptionType(option.type);
    debug << ',' << (option.direction == Qt::RightToLeft ? "RightToLeft" : "LeftToRight");
    debug << ',' << option.state;
    debug << ',' << option.rect;
    debug << ',' << option.styleObject;
    debug << ')';
#else
    Q_UNUSED(option);
#endif
    return debug;
}
#endif

} // namespace QQC2

QT_END_NAMESPACE
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtCore/qrect.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qpalette.h>

//  reads the data member int QQC2::QStyleOption::version
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC212QStyleOption7version(QQC2::QStyleOption *self) {
  return self->version;
}

//  writes the data member int QQC2::QStyleOption::version
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption7version(
    QQC2::QStyleOption *self,
    int value) {
  self->version = value;
}

//  reads the data member int QQC2::QStyleOption::type
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC212QStyleOption4type(QQC2::QStyleOption *self) {
  return self->type;
}

//  writes the data member int QQC2::QStyleOption::type
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption4type(
    QQC2::QStyleOption *self,
    int value) {
  self->type = value;
}

//  reads the data member QStyle::State QQC2::QStyleOption::state
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC212QStyleOption5state(QQC2::QStyleOption *self) {
  return static_cast<int>(self->state.toInt());
}

//  writes the data member QStyle::State QQC2::QStyleOption::state
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption5state(
    QQC2::QStyleOption *self,
    int value) {
  self->state = QFlags<QQC2::QStyle::StateFlag>::fromInt(value);
}

//  reads the data member Qt::LayoutDirection QQC2::QStyleOption::direction
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_4QQC212QStyleOption9direction(
    QQC2::QStyleOption *self) {
  return self->direction;
}

//  writes the data member Qt::LayoutDirection QQC2::QStyleOption::direction
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption9direction(
    QQC2::QStyleOption *self,
    Qt::LayoutDirection value) {
  self->direction = value;
}

//  reads the data member QRect QQC2::QStyleOption::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC212QStyleOption4rect(QQC2::QStyleOption *self) {
  return &self->rect;
}

//  writes the data member QRect QQC2::QStyleOption::rect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption4rect(
    QQC2::QStyleOption *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QFontMetrics QQC2::QStyleOption::fontMetrics
extern "C" Q_DECL_EXPORT
QFontMetrics *ritual_get_4QQC212QStyleOption11fontMetrics(
    QQC2::QStyleOption *self) {
  return &self->fontMetrics;
}

//  writes the data member QFontMetrics QQC2::QStyleOption::fontMetrics
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption11fontMetrics(
    QQC2::QStyleOption *self,
    const QFontMetrics *value) {
  self->fontMetrics = *value;
}

//  reads the data member QPalette QQC2::QStyleOption::palette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_4QQC212QStyleOption7palette(QQC2::QStyleOption *self) {
  return &self->palette;
}

//  writes the data member QPalette QQC2::QStyleOption::palette
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption7palette(
    QQC2::QStyleOption *self,
    const QPalette *value) {
  self->palette = *value;
}

//  reads the data member QObject * QQC2::QStyleOption::styleObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_4QQC212QStyleOption11styleObject(
    QQC2::QStyleOption *self) {
  return self->styleObject;
}

//  writes the data member QObject * QQC2::QStyleOption::styleObject
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption11styleObject(
    QQC2::QStyleOption *self,
    QObject *value) {
  self->styleObject = value;
}

//  reads the data member QQuickItem * QQC2::QStyleOption::control
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_4QQC212QStyleOption7control(
    QQC2::QStyleOption *self) {
  return self->control;
}

//  writes the data member QQuickItem * QQC2::QStyleOption::control
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption7control(
    QQC2::QStyleOption *self,
    QQuickItem *value) {
  self->control = value;
}

//  reads the data member QWindow * QQC2::QStyleOption::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_4QQC212QStyleOption6window(QQC2::QStyleOption *self) {
  return self->window;
}

//  writes the data member QWindow * QQC2::QStyleOption::window
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption6window(
    QQC2::QStyleOption *self,
    QWindow *value) {
  self->window = value;
}
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)


//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/private/qguiapplication_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 16, as _ZN4QQC212QStyleOptionC1Eii
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::QStyleOption(int version, int type)
    : version(version), type(type), state(QStyle::State_None),
      direction(QGuiApplication::layoutDirection()), fontMetrics(QFont()),
      styleObject(nullptr), control(nullptr), window(nullptr)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 35, as _ZN4QQC212QStyleOptionC1ERKS0_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::QStyleOption(const QStyleOption &other)
    : version(Version), type(Type), state(other.state),
      direction(other.direction), rect(other.rect), fontMetrics(other.fontMetrics),
      palette(other.palette), styleObject(other.styleObject),
      control(other.control), window(other.window)
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD1Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 47, as _ZN4QQC212QStyleOptionaSERKS0_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption &QStyleOption::operator=(const QStyleOption &other)
{
    control = other.control;
    window = other.window;
    state = other.state;
    direction = other.direction;
    rect = other.rect;
    fontMetrics = other.fontMetrics;
    palette = other.palette;
    styleObject = other.styleObject;
    return *this;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

//  QQC2::QStyleOption::QStyleOption(int version, int type)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOption *ritual_ZN4QQC212QStyleOptionC1Eii(
    int version,
    int type) {
  return new QQC2::QStyleOption(version, type);
}

//  QQC2::QStyleOption::QStyleOption(const QStyleOption &other)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOption *ritual_ZN4QQC212QStyleOptionC1ERKS0_(
    const QQC2::QStyleOption *other) {
  return new QQC2::QStyleOption(*other);
}

//  QQC2::QStyleOption::~QStyleOption()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC212QStyleOptionD1Ev(QQC2::QStyleOption *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
