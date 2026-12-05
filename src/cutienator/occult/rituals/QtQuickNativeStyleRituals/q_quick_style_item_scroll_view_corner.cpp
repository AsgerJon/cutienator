//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.
//  h, Qt 6.12.0. Edited by hand on 2026-11-25: the includes of the headers
//  'QtQuickNativeStyle/qtquicknativestyleexports.h' and
//  'QtQuickNativeStyle/QtQuickNativeStyle' are taken out, no Qt installs
//  them. Qt does not export this class, so what the generator took from Qt's
//  source (the bodies of 'paintEvent', 'calculateGeometry' and
//  'initStyleOption', which call functions of Qt's library that are not
//  exported), the 'own_' rituals and the rituals of 'tr' and 'qt_metacast'
//  are taken out: only the virtual functions called through the object are
//  left. The private 'initStyleOption' is no virtual function and goes with
//  them. Edited by hand on 2026-11-30, again: for macOS, where Qt's library
//  exports nothing of the class, the whole of Qt's
//  qquickstyleitemscrollviewcorner.cpp is taken, with moc's code, after the
//  first include: the one definition of each of its functions, which the
//  constructor, 'tr' and the 'own_' paintEvent the generator added since
//  need (macOS refused its table of virtual functions and its meta-object);
//  the inline copy of initStyleOption goes, and the 'own_' ritual calls Qt's
//  paintEvent by its class, as there is no Own class here. Kept as it is
//  when the generator runs again. Edited again on 2026-11-29: the rituals
//  added at the end (phase 2) stand under the same condition, with the code
//  of Qt's they need, which Qt's library offers under no name, taken from
//  Qt's source.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h>

#if defined(Q_OS_MACOS)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.
#include <QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h>

#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>

StyleItemGeometry QQuickStyleItemScrollViewCorner::calculateGeometry()
{
    QStyleOptionSlider styleOption;
    initStyleOption(styleOption);

    StyleItemGeometry geometry;

    // The size of the corner should be the width of the vertical
    // scrollbar and the height of the horizontal scrollbar.
    styleOption.orientation = Qt::Vertical;
    const auto vScrollBarWidth = style()->sizeFromContents(QStyle::CT_ScrollBar, &styleOption, QSize(0, 0)).width();
    styleOption.orientation = Qt::Horizontal;
    const auto hScrollBarHeight = style()->sizeFromContents(QStyle::CT_ScrollBar, &styleOption, QSize(0, 0)).height();

    geometry.minimumSize = QSize(vScrollBarWidth, hScrollBarHeight);
    geometry.implicitSize = geometry.minimumSize;

    return geometry;
}

void QQuickStyleItemScrollViewCorner::paintEvent(QPainter *painter) const
{
    QStyleOptionSlider styleOption;
    initStyleOption(styleOption);

    // Grab a center piece of a vertical scrollbar groove onto a QImage, and use this
    // image to draw a corner. We draw the corner by first drawing the piece as it is, and
    // then rotate it 90 degrees, clip it into a triangle, and draw it once more on top.
    // The result is that we end up with one vertical and one horizontal triangle that
    // together form a filled corner rectangle.

    styleOption.orientation = Qt::Vertical;

    const qreal scale = window()->effectiveDevicePixelRatio();
    const int grooveWidth = minimumSize().width();
    const int grooveHeight = minimumSize().height();
    const QSize scrollBarMinSize = style()->sizeFromContents(QStyle::CT_ScrollBar, &styleOption, QSize(0, 0));
    const QSize scrollBarSize = scrollBarMinSize + QSize(0, grooveHeight);
    const int hStart = scrollBarMinSize.height() / 2;
    const QRect targetImageRect(0, hStart * scale, grooveWidth * scale, grooveHeight * scale);

    QImage scrollBarImage(scrollBarSize * scale, QImage::Format_ARGB32_Premultiplied);
    scrollBarImage.setDevicePixelRatio(scale);
    scrollBarImage.fill(Qt::transparent);
    QPainter scrollBarPainter(&scrollBarImage);
    styleOption.rect = QRect(QPoint(0, 0), scrollBarSize);
    style()->drawComplexControl(QStyle::CC_ScrollBar, &styleOption, &scrollBarPainter);

    // Draw vertical groove
    painter->drawImage(QPoint(0, 0), scrollBarImage, targetImageRect);

    QPainterPath path;
    path.moveTo(0, 0);
    path.lineTo(0, grooveHeight);
    path.lineTo(grooveWidth, grooveHeight);
    path.closeSubpath();

    QTransform transform;
    transform.translate(grooveWidth, 0);
    transform.rotate(90);

    painter->save();
    painter->setCompositionMode(QPainter::CompositionMode_Source);
    painter->setClipPath(path);
    painter->setTransform(transform);
    // Draw horizontal groove, clipped to a triangle
    painter->drawImage(QPoint(0, 0), scrollBarImage, targetImageRect);
    painter->restore();
}

void QQuickStyleItemScrollViewCorner::initStyleOption(QStyleOptionSlider &styleOption) const
{
    initStyleOptionBase(styleOption);

    styleOption.subControls = QStyle::SC_ScrollBarGroove;
    styleOption.activeSubControls = QStyle::SC_None;
    styleOption.pageStep = 1000;
    styleOption.minimum = 0;
    styleOption.maximum = 1;
    styleOption.sliderValue = 0;
}

//  moc of Qt 6.12.0, for qquickstyleitemscrollviewcorner_p.h
/****************************************************************************
** Meta object code from reading C++ file 'qquickstyleitemscrollviewcorner_p.h'
**
** Created by: The Qt Meta Object Compiler version 69 (Qt 6.12.0)
**
** WARNING! All changes made in this file will be lost!
*****************************************************************************/

#include <QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h>
#include <QtCore/qmetatype.h>

#include <QtCore/qtmochelpers.h>

#include <memory>


#include <QtCore/qxptype_traits.h>
#if !defined(Q_MOC_OUTPUT_REVISION)
#error "The header file 'qquickstyleitemscrollviewcorner_p.h' doesn't include <QObject>."
#elif Q_MOC_OUTPUT_REVISION != 69
#error "This file was generated using the moc from 6.12.0. It"
#error "cannot be used with the include files from this version of Qt."
#error "(The moc has changed too much.)"
#endif

#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t {};
} // unnamed namespace

template <> constexpr inline auto QQuickStyleItemScrollViewCorner::qt_create_metaobjectdata<qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QQuickStyleItemScrollViewCorner"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QQuickStyleItemScrollViewCorner, qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QQuickStyleItemScrollViewCorner::staticMetaObject = { {
    QMetaObject::SuperData::link<QQuickStyleItem::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t>.metaTypes,
    nullptr
} };

void QQuickStyleItemScrollViewCorner::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QQuickStyleItemScrollViewCorner *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QQuickStyleItemScrollViewCorner::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QQuickStyleItemScrollViewCorner::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN31QQuickStyleItemScrollViewCornerE_t>.strings))
        return static_cast<void*>(this);
    return QQuickStyleItem::qt_metacast(_clname);
}

int QQuickStyleItemScrollViewCorner::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QQuickStyleItem::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitemscrollviewcorner.cpp, line 80, as _ZNK31QQuickStyleItemScrollViewCorner15initStyleOptionERN4QQC218QStyleOptionSliderE
inline void QQuickStyleItemScrollViewCorner::initStyleOption(QStyleOptionSlider &styleOption) const
{
    initStyleOptionBase(styleOption);

    styleOption.subControls = QStyle::SC_ScrollBarGroove;
    styleOption.activeSubControls = QStyle::SC_None;
    styleOption.pageStep = 1000;
    styleOption.minimum = 0;
    styleOption.maximum = 1;
    styleOption.sliderValue = 0;
}
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_MACOS)

//  const QMetaObject *QQuickStyleItemScrollViewCorner::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QQuickStyleItemScrollViewCorner10metaObjectEv(
    const QQuickStyleItemScrollViewCorner *self) {
  return self->metaObject();
}

//  QQuickStyleItemScrollViewCorner::~QQuickStyleItemScrollViewCorner()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuickStyleItemScrollViewCornerD1Ev(
    QQuickStyleItemScrollViewCorner *self) {
  delete self;
}

//  void QQuickStyleItemScrollViewCorner::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK31QQuickStyleItemScrollViewCorner10paintEventEP8QPainter(
    const QQuickStyleItemScrollViewCorner *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItemScrollViewCorner::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN31QQuickStyleItemScrollViewCorner17calculateGeometryEv(
    QQuickStyleItemScrollViewCorner *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickstyleitemscrollviewcorner_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  initStyleOption: in the whole of Qt's source above.

//  QQuickStyleItemScrollViewCorner::QQuickStyleItemScrollViewCorner()
extern "C" Q_DECL_EXPORT
QQuickStyleItemScrollViewCorner *ritual_ZN31QQuickStyleItemScrollViewCornerC1Ev() {
  return new QQuickStyleItemScrollViewCorner();
}

#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS)
#include <QtCore/qstring.h>

//  QString QQuickStyleItemScrollViewCorner::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QQuickStyleItemScrollViewCorner2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickStyleItemScrollViewCorner::tr(s, c, n));
}

//  void QQuickStyleItemScrollViewCorner::initStyleOption(QStyleOptionSlider
//      &styleOption) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK31QQuickStyleItemScrollViewCorner15initStyleOptionERN4QQC218QStyleOptionSliderE(
    const QQuickStyleItemScrollViewCorner *self,
    QStyleOptionSlider *styleOption) {
  self->initStyleOption(*styleOption);
}

//  void QQuickStyleItemScrollViewCorner::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK31QQuickStyleItemScrollViewCorner10paintEventEP8QPainter(
    const QQuickStyleItemScrollViewCorner *self,
    QPainter *painter) {
  //  Qt's own paintEvent, not one a subclass of Python's put in its
  //  place: the class has no Own class here; its code is Qt's, above.
  self->QQuickStyleItemScrollViewCorner::paintEvent(painter);
}

#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_MACOS)

//  void *QQuickStyleItemScrollViewCorner::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QQuickStyleItemScrollViewCorner11qt_metacastEPKc(
    QQuickStyleItemScrollViewCorner *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickStyleItemScrollViewCorner::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QQuickStyleItemScrollViewCorner11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickStyleItemScrollViewCorner *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

#endif  // defined(Q_OS_MACOS)
