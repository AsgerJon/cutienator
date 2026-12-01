//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt builds QuickNativeStyle for macOS and Windows only, so the whole
//  file stands under that. Qt does not export the struct and its
//  header declares no function of it. The default constructor and the
//  destructor are the implicit ones, written as 'new' and 'delete'
//  for Python to make and free it.
//  Not written: the 'operator<<' to a QDebug, which Qt's library does
//  not offer. No file of QtWidgets is included, as 'QStyle' would
//  then be ambiguous in the headers of this part.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>

//  StyleItemGeometry::StyleItemGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN17StyleItemGeometryC1Ev() {
  return new StyleItemGeometry();
}

//  StyleItemGeometry::~StyleItemGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN17StyleItemGeometryD1Ev(StyleItemGeometry *self) {
  delete self;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qmargins.h>

//  StyleItemGeometry::StyleItemGeometry(const StyleItemGeometry &other)
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN17StyleItemGeometryC1ERKS_(
    const StyleItemGeometry *other) {
  return new StyleItemGeometry(*other);
}

//  reads the data member QSize StyleItemGeometry::minimumSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_17StyleItemGeometry11minimumSize(StyleItemGeometry *self) {
  return &self->minimumSize;
}

//  writes the data member QSize StyleItemGeometry::minimumSize
extern "C" Q_DECL_EXPORT
void ritual_set_17StyleItemGeometry11minimumSize(
    StyleItemGeometry *self,
    const QSize *value) {
  self->minimumSize = *value;
}

//  reads the data member QSize StyleItemGeometry::implicitSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_17StyleItemGeometry12implicitSize(
    StyleItemGeometry *self) {
  return &self->implicitSize;
}

//  writes the data member QSize StyleItemGeometry::implicitSize
extern "C" Q_DECL_EXPORT
void ritual_set_17StyleItemGeometry12implicitSize(
    StyleItemGeometry *self,
    const QSize *value) {
  self->implicitSize = *value;
}

//  reads the data member QRect StyleItemGeometry::contentRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_17StyleItemGeometry11contentRect(StyleItemGeometry *self) {
  return &self->contentRect;
}

//  writes the data member QRect StyleItemGeometry::contentRect
extern "C" Q_DECL_EXPORT
void ritual_set_17StyleItemGeometry11contentRect(
    StyleItemGeometry *self,
    const QRect *value) {
  self->contentRect = *value;
}

//  reads the data member QRect StyleItemGeometry::layoutRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_17StyleItemGeometry10layoutRect(StyleItemGeometry *self) {
  return &self->layoutRect;
}

//  writes the data member QRect StyleItemGeometry::layoutRect
extern "C" Q_DECL_EXPORT
void ritual_set_17StyleItemGeometry10layoutRect(
    StyleItemGeometry *self,
    const QRect *value) {
  self->layoutRect = *value;
}

//  reads the data member QMargins StyleItemGeometry::ninePatchMargins
extern "C" Q_DECL_EXPORT
QMargins *ritual_get_17StyleItemGeometry16ninePatchMargins(
    StyleItemGeometry *self) {
  return &self->ninePatchMargins;
}

//  writes the data member QMargins StyleItemGeometry::ninePatchMargins
extern "C" Q_DECL_EXPORT
void ritual_set_17StyleItemGeometry16ninePatchMargins(
    StyleItemGeometry *self,
    const QMargins *value) {
  self->ninePatchMargins = *value;
}

//  reads the data member qreal StyleItemGeometry::focusFrameRadius
extern "C" Q_DECL_EXPORT
qreal ritual_get_17StyleItemGeometry16focusFrameRadius(
    StyleItemGeometry *self) {
  return self->focusFrameRadius;
}

//  writes the data member qreal StyleItemGeometry::focusFrameRadius
extern "C" Q_DECL_EXPORT
void ritual_set_17StyleItemGeometry16focusFrameRadius(
    StyleItemGeometry *self,
    qreal value) {
  self->focusFrameRadius = value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
