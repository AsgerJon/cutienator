//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(toolbutton)
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionToolButton::QStyleOptionToolButton()
extern "C" Q_DECL_EXPORT
QStyleOptionToolButton *ritual_ZN22QStyleOptionToolButtonC1Ev() {
  return new QStyleOptionToolButton();
}

//  QStyleOptionToolButton::QStyleOptionToolButton(const
//      QStyleOptionToolButton &other)
extern "C" Q_DECL_EXPORT
QStyleOptionToolButton *ritual_ZN22QStyleOptionToolButtonC1ERKS_(
    const QStyleOptionToolButton *other) {
  return new QStyleOptionToolButton(*other);
}

//  QStyleOptionToolButton &QStyleOptionToolButton::operator=(const
//      QStyleOptionToolButton &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionToolButton *ritual_ZN22QStyleOptionToolButtonaSERKS_(
    QStyleOptionToolButton *self,
    const QStyleOptionToolButton *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionToolButton::QStyleOptionToolButton(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionToolButton *ritual_ZN22QStyleOptionToolButtonC1Ei(int version) {
  return new QStyleOptionToolButton(version);
}

//  QStyleOptionToolButton::~QStyleOptionToolButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QStyleOptionToolButtonD1Ev(QStyleOptionToolButton *self) {
  delete self;
}

#endif  // QT_CONFIG(toolbutton)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(toolbutton)
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qfont.h>

//  reads the data member ToolButtonFeatures QStyleOptionToolButton::features
extern "C" Q_DECL_EXPORT
int ritual_get_22QStyleOptionToolButton8features(
    QStyleOptionToolButton *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ToolButtonFeatures
//      QStyleOptionToolButton::features
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton8features(
    QStyleOptionToolButton *self,
    int value) {
  self->features = QFlags<QStyleOptionToolButton::ToolButtonFeature>::fromInt(value);
}

//  reads the data member QIcon QStyleOptionToolButton::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_22QStyleOptionToolButton4icon(
    QStyleOptionToolButton *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionToolButton::icon
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton4icon(
    QStyleOptionToolButton *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QSize QStyleOptionToolButton::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QStyleOptionToolButton8iconSize(
    QStyleOptionToolButton *self) {
  return &self->iconSize;
}

//  writes the data member QSize QStyleOptionToolButton::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton8iconSize(
    QStyleOptionToolButton *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  reads the data member QString QStyleOptionToolButton::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QStyleOptionToolButton4text(
    QStyleOptionToolButton *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionToolButton::text
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton4text(
    QStyleOptionToolButton *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::ArrowType QStyleOptionToolButton::arrowType
extern "C" Q_DECL_EXPORT
Qt::ArrowType ritual_get_22QStyleOptionToolButton9arrowType(
    QStyleOptionToolButton *self) {
  return self->arrowType;
}

//  writes the data member Qt::ArrowType QStyleOptionToolButton::arrowType
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton9arrowType(
    QStyleOptionToolButton *self,
    Qt::ArrowType value) {
  self->arrowType = value;
}

//  reads the data member Qt::ToolButtonStyle
//      QStyleOptionToolButton::toolButtonStyle
extern "C" Q_DECL_EXPORT
Qt::ToolButtonStyle ritual_get_22QStyleOptionToolButton15toolButtonStyle(
    QStyleOptionToolButton *self) {
  return self->toolButtonStyle;
}

//  writes the data member Qt::ToolButtonStyle
//      QStyleOptionToolButton::toolButtonStyle
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton15toolButtonStyle(
    QStyleOptionToolButton *self,
    Qt::ToolButtonStyle value) {
  self->toolButtonStyle = value;
}

//  reads the data member QPoint QStyleOptionToolButton::pos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_22QStyleOptionToolButton3pos(
    QStyleOptionToolButton *self) {
  return &self->pos;
}

//  writes the data member QPoint QStyleOptionToolButton::pos
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton3pos(
    QStyleOptionToolButton *self,
    const QPoint *value) {
  self->pos = *value;
}

//  reads the data member QFont QStyleOptionToolButton::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_22QStyleOptionToolButton4font(
    QStyleOptionToolButton *self) {
  return &self->font;
}

//  writes the data member QFont QStyleOptionToolButton::font
extern "C" Q_DECL_EXPORT
void ritual_set_22QStyleOptionToolButton4font(
    QStyleOptionToolButton *self,
    const QFont *value) {
  self->font = *value;
}

#endif  // QT_CONFIG(toolbutton)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(toolbutton)

//  the QMetaType of QStyleOptionToolButton, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionToolButton() {
  return new QMetaType(QMetaType::fromType<QStyleOptionToolButton>());
}

#endif  // QT_CONFIG(toolbutton)
