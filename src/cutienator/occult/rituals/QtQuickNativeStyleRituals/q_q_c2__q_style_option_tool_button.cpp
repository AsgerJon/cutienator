//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the include of the global header
//  'QtQuickNativeStyle/QtQuickNativeStyle' is taken out, no Qt installs
//  it. Qt builds the part for macOS and Windows only
//  (quickcontrols2-macos, quickcontrols2-windows), so the whole file
//  stands under that condition. Kept as it is when the generator runs
//  again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qfont.h>

//  QStyleOptionToolButton &QQC2::QStyleOptionToolButton::operator=(const
//      QStyleOptionToolButton &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionToolButton *ritual_ZN4QQC222QStyleOptionToolButtonaSERKS0_(
    QQC2::QStyleOptionToolButton *self,
    const QQC2::QStyleOptionToolButton *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member ToolButtonFeatures
//      QQC2::QStyleOptionToolButton::features
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC222QStyleOptionToolButton8features(
    QQC2::QStyleOptionToolButton *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ToolButtonFeatures
//      QQC2::QStyleOptionToolButton::features
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton8features(
    QQC2::QStyleOptionToolButton *self,
    int value) {
  self->features = QFlags<QQC2::QStyleOptionToolButton::ToolButtonFeature>::fromInt(value);
}

//  reads the data member QIcon QQC2::QStyleOptionToolButton::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC222QStyleOptionToolButton4icon(
    QQC2::QStyleOptionToolButton *self) {
  return &self->icon;
}

//  writes the data member QIcon QQC2::QStyleOptionToolButton::icon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton4icon(
    QQC2::QStyleOptionToolButton *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QSize QQC2::QStyleOptionToolButton::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_4QQC222QStyleOptionToolButton8iconSize(
    QQC2::QStyleOptionToolButton *self) {
  return &self->iconSize;
}

//  writes the data member QSize QQC2::QStyleOptionToolButton::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton8iconSize(
    QQC2::QStyleOptionToolButton *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  reads the data member QString QQC2::QStyleOptionToolButton::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC222QStyleOptionToolButton4text(
    QQC2::QStyleOptionToolButton *self) {
  return new QString(self->text);
}

//  writes the data member QString QQC2::QStyleOptionToolButton::text
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton4text(
    QQC2::QStyleOptionToolButton *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::ArrowType
//      QQC2::QStyleOptionToolButton::arrowType
extern "C" Q_DECL_EXPORT
Qt::ArrowType ritual_get_4QQC222QStyleOptionToolButton9arrowType(
    QQC2::QStyleOptionToolButton *self) {
  return self->arrowType;
}

//  writes the data member Qt::ArrowType
//      QQC2::QStyleOptionToolButton::arrowType
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton9arrowType(
    QQC2::QStyleOptionToolButton *self,
    Qt::ArrowType value) {
  self->arrowType = value;
}

//  reads the data member Qt::ToolButtonStyle
//      QQC2::QStyleOptionToolButton::toolButtonStyle
extern "C" Q_DECL_EXPORT
Qt::ToolButtonStyle ritual_get_4QQC222QStyleOptionToolButton15toolButtonStyle(
    QQC2::QStyleOptionToolButton *self) {
  return self->toolButtonStyle;
}

//  writes the data member Qt::ToolButtonStyle
//      QQC2::QStyleOptionToolButton::toolButtonStyle
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton15toolButtonStyle(
    QQC2::QStyleOptionToolButton *self,
    Qt::ToolButtonStyle value) {
  self->toolButtonStyle = value;
}

//  reads the data member QPoint QQC2::QStyleOptionToolButton::pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_4QQC222QStyleOptionToolButton3pos(
    QQC2::QStyleOptionToolButton *self) {
  return &self->pos;
}

//  writes the data member QPoint QQC2::QStyleOptionToolButton::pos
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton3pos(
    QQC2::QStyleOptionToolButton *self,
    const QPoint *value) {
  self->pos = *value;
}

//  reads the data member QFont QQC2::QStyleOptionToolButton::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_4QQC222QStyleOptionToolButton4font(
    QQC2::QStyleOptionToolButton *self) {
  return &self->font;
}

//  writes the data member QFont QQC2::QStyleOptionToolButton::font
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionToolButton4font(
    QQC2::QStyleOptionToolButton *self,
    const QFont *value) {
  self->font = *value;
}
