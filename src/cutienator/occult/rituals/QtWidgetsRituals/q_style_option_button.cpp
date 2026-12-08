//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionButton::QStyleOptionButton()
extern "C" Q_DECL_EXPORT
QStyleOptionButton *ritual_ZN18QStyleOptionButtonC1Ev() {
  return new QStyleOptionButton();
}

//  QStyleOptionButton::QStyleOptionButton(const QStyleOptionButton &other)
extern "C" Q_DECL_EXPORT
QStyleOptionButton *ritual_ZN18QStyleOptionButtonC1ERKS_(
    const QStyleOptionButton *other) {
  return new QStyleOptionButton(*other);
}

//  QStyleOptionButton &QStyleOptionButton::operator=(const
//      QStyleOptionButton &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionButton *ritual_ZN18QStyleOptionButtonaSERKS_(
    QStyleOptionButton *self,
    const QStyleOptionButton *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionButton::QStyleOptionButton(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionButton *ritual_ZN18QStyleOptionButtonC1Ei(int version) {
  return new QStyleOptionButton(version);
}

//  QStyleOptionButton::~QStyleOptionButton()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleOptionButtonD1Ev(QStyleOptionButton *self) {
  delete self;
}

//  reads the data member ButtonFeatures QStyleOptionButton::features
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionButton8features(QStyleOptionButton *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member ButtonFeatures QStyleOptionButton::features
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionButton8features(
    QStyleOptionButton *self,
    int value) {
  self->features = QFlags<QStyleOptionButton::ButtonFeature>::fromInt(value);
}

//  reads the data member QString QStyleOptionButton::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QStyleOptionButton4text(QStyleOptionButton *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionButton::text
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionButton4text(
    QStyleOptionButton *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QStyleOptionButton::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_18QStyleOptionButton4icon(QStyleOptionButton *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionButton::icon
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionButton4icon(
    QStyleOptionButton *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QSize QStyleOptionButton::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_18QStyleOptionButton8iconSize(QStyleOptionButton *self) {
  return &self->iconSize;
}

//  writes the data member QSize QStyleOptionButton::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionButton8iconSize(
    QStyleOptionButton *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  the QMetaType of QStyleOptionButton, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionButton() {
  return new QMetaType(QMetaType::fromType<QStyleOptionButton>());
}
