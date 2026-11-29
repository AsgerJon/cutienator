//  Edited by hand on 2026-11-25: the compiler found no file
//  'QtQuickNativeStyle/QtQuickNativeStyle' in Qt's Linux kit, as Qt
//  builds QtQuickNativeStyle for macOS and Windows only, so the file
//  stands under that condition and includes the header directly.
//  The class is not exported by Qt and has no virtual function: its
//  constructors and copy constructor call functions Qt's library
//  does not offer, so no ritual is written. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>

//  QStyleOptionTabWidgetFrame
//      &QQC2::QStyleOptionTabWidgetFrame::operator=(const
//      QStyleOptionTabWidgetFrame &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTabWidgetFrame *ritual_ZN4QQC226QStyleOptionTabWidgetFrameaSERKS0_(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QQC2::QStyleOptionTabWidgetFrame *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member int QQC2::QStyleOptionTabWidgetFrame::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC226QStyleOptionTabWidgetFrame9lineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return self->lineWidth;
}

//  writes the data member int QQC2::QStyleOptionTabWidgetFrame::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame9lineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QQC2::QStyleOptionTabWidgetFrame::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC226QStyleOptionTabWidgetFrame12midLineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return self->midLineWidth;
}

//  writes the data member int QQC2::QStyleOptionTabWidgetFrame::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame12midLineWidth(
    QQC2::QStyleOptionTabWidgetFrame *self,
    int value) {
  self->midLineWidth = value;
}

//  reads the data member QStyleOptionTab::Shape
//      QQC2::QStyleOptionTabWidgetFrame::shape
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionTab::Shape ritual_get_4QQC226QStyleOptionTabWidgetFrame5shape(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return self->shape;
}

//  writes the data member QStyleOptionTab::Shape
//      QQC2::QStyleOptionTabWidgetFrame::shape
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame5shape(
    QQC2::QStyleOptionTabWidgetFrame *self,
    QQC2::QStyleOptionTab::Shape value) {
  self->shape = value;
}

//  reads the data member QSize QQC2::QStyleOptionTabWidgetFrame::tabBarSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC226QStyleOptionTabWidgetFrame10tabBarSize(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->tabBarSize;
}

//  writes the data member QSize QQC2::QStyleOptionTabWidgetFrame::tabBarSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame10tabBarSize(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->tabBarSize = *value;
}

//  reads the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC226QStyleOptionTabWidgetFrame21rightCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->rightCornerWidgetSize;
}

//  writes the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::rightCornerWidgetSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame21rightCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->rightCornerWidgetSize = *value;
}

//  reads the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC226QStyleOptionTabWidgetFrame20leftCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->leftCornerWidgetSize;
}

//  writes the data member QSize
//      QQC2::QStyleOptionTabWidgetFrame::leftCornerWidgetSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame20leftCornerWidgetSize(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QSize *value) {
  self->leftCornerWidgetSize = *value;
}

//  reads the data member QRect QQC2::QStyleOptionTabWidgetFrame::tabBarRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC226QStyleOptionTabWidgetFrame10tabBarRect(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->tabBarRect;
}

//  writes the data member QRect QQC2::QStyleOptionTabWidgetFrame::tabBarRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame10tabBarRect(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QRect *value) {
  self->tabBarRect = *value;
}

//  reads the data member QRect
//      QQC2::QStyleOptionTabWidgetFrame::selectedTabRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC226QStyleOptionTabWidgetFrame15selectedTabRect(
    QQC2::QStyleOptionTabWidgetFrame *self) {
  return &self->selectedTabRect;
}

//  writes the data member QRect
//      QQC2::QStyleOptionTabWidgetFrame::selectedTabRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC226QStyleOptionTabWidgetFrame15selectedTabRect(
    QQC2::QStyleOptionTabWidgetFrame *self,
    const QRect *value) {
  self->selectedTabRect = *value;
}
