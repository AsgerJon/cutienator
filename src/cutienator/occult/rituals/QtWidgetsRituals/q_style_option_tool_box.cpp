//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionToolBox::QStyleOptionToolBox()
extern "C" Q_DECL_EXPORT
QStyleOptionToolBox *ritual_ZN19QStyleOptionToolBoxC1Ev() {
  return new QStyleOptionToolBox();
}

//  QStyleOptionToolBox::QStyleOptionToolBox(const QStyleOptionToolBox
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionToolBox *ritual_ZN19QStyleOptionToolBoxC1ERKS_(
    const QStyleOptionToolBox *other) {
  return new QStyleOptionToolBox(*other);
}

//  QStyleOptionToolBox &QStyleOptionToolBox::operator=(const
//      QStyleOptionToolBox &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionToolBox *ritual_ZN19QStyleOptionToolBoxaSERKS_(
    QStyleOptionToolBox *self,
    const QStyleOptionToolBox *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionToolBox::QStyleOptionToolBox(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionToolBox *ritual_ZN19QStyleOptionToolBoxC1Ei(int version) {
  return new QStyleOptionToolBox(version);
}

//  QStyleOptionToolBox::~QStyleOptionToolBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStyleOptionToolBoxD1Ev(QStyleOptionToolBox *self) {
  delete self;
}

//  reads the data member QString QStyleOptionToolBox::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QStyleOptionToolBox4text(QStyleOptionToolBox *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionToolBox::text
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBox4text(
    QStyleOptionToolBox *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QIcon QStyleOptionToolBox::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_19QStyleOptionToolBox4icon(QStyleOptionToolBox *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionToolBox::icon
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBox4icon(
    QStyleOptionToolBox *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member TabPosition QStyleOptionToolBox::position
extern "C" Q_DECL_EXPORT
QStyleOptionToolBox::TabPosition ritual_get_19QStyleOptionToolBox8position(
    QStyleOptionToolBox *self) {
  return self->position;
}

//  writes the data member TabPosition QStyleOptionToolBox::position
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBox8position(
    QStyleOptionToolBox *self,
    QStyleOptionToolBox::TabPosition value) {
  self->position = value;
}

//  reads the data member SelectedPosition
//      QStyleOptionToolBox::selectedPosition
extern "C" Q_DECL_EXPORT
QStyleOptionToolBox::SelectedPosition ritual_get_19QStyleOptionToolBox16selectedPosition(
    QStyleOptionToolBox *self) {
  return self->selectedPosition;
}

//  writes the data member SelectedPosition
//      QStyleOptionToolBox::selectedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionToolBox16selectedPosition(
    QStyleOptionToolBox *self,
    QStyleOptionToolBox::SelectedPosition value) {
  self->selectedPosition = value;
}

//  the QMetaType of QStyleOptionToolBox, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionToolBox() {
  return new QMetaType(QMetaType::fromType<QStyleOptionToolBox>());
}
