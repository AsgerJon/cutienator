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

//  QStyleOptionToolBar &QQC2::QStyleOptionToolBar::operator=(const
//      QStyleOptionToolBar &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar *ritual_ZN4QQC219QStyleOptionToolBaraSERKS0_(
    QQC2::QStyleOptionToolBar *self,
    const QQC2::QStyleOptionToolBar *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionOfLine
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar::ToolBarPosition ritual_get_4QQC219QStyleOptionToolBar14positionOfLine(
    QQC2::QStyleOptionToolBar *self) {
  return self->positionOfLine;
}

//  writes the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionOfLine
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar14positionOfLine(
    QQC2::QStyleOptionToolBar *self,
    QQC2::QStyleOptionToolBar::ToolBarPosition value) {
  self->positionOfLine = value;
}

//  reads the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionWithinLine
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolBar::ToolBarPosition ritual_get_4QQC219QStyleOptionToolBar18positionWithinLine(
    QQC2::QStyleOptionToolBar *self) {
  return self->positionWithinLine;
}

//  writes the data member ToolBarPosition
//      QQC2::QStyleOptionToolBar::positionWithinLine
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar18positionWithinLine(
    QQC2::QStyleOptionToolBar *self,
    QQC2::QStyleOptionToolBar::ToolBarPosition value) {
  self->positionWithinLine = value;
}

//  reads the data member Qt::ToolBarArea
//      QQC2::QStyleOptionToolBar::toolBarArea
extern "C" Q_DECL_EXPORT
Qt::ToolBarArea ritual_get_4QQC219QStyleOptionToolBar11toolBarArea(
    QQC2::QStyleOptionToolBar *self) {
  return self->toolBarArea;
}

//  writes the data member Qt::ToolBarArea
//      QQC2::QStyleOptionToolBar::toolBarArea
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar11toolBarArea(
    QQC2::QStyleOptionToolBar *self,
    Qt::ToolBarArea value) {
  self->toolBarArea = value;
}

//  reads the data member ToolBarFeatures QQC2::QStyleOptionToolBar::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionToolBar8features(
    QQC2::QStyleOptionToolBar *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ToolBarFeatures
//      QQC2::QStyleOptionToolBar::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar8features(
    QQC2::QStyleOptionToolBar *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionToolBar::ToolBarFeature>::fromInt(value);
}

//  reads the data member int QQC2::QStyleOptionToolBar::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionToolBar9lineWidth(
    QQC2::QStyleOptionToolBar *self) {
  return self->lineWidth;
}

//  writes the data member int QQC2::QStyleOptionToolBar::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar9lineWidth(
    QQC2::QStyleOptionToolBar *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QQC2::QStyleOptionToolBar::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC219QStyleOptionToolBar12midLineWidth(
    QQC2::QStyleOptionToolBar *self) {
  return self->midLineWidth;
}

//  writes the data member int QQC2::QStyleOptionToolBar::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QStyleOptionToolBar12midLineWidth(
    QQC2::QStyleOptionToolBar *self,
    int value) {
  self->midLineWidth = value;
}
