//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qicon.h>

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionToolBox, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionToolBox() {
  return new QMetaType(QMetaType::fromType<QStyleOptionToolBox>());
}
