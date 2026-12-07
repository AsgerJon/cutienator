//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(spinbox)
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionSpinBox::QStyleOptionSpinBox()
extern "C" Q_DECL_EXPORT
QStyleOptionSpinBox *ritual_ZN19QStyleOptionSpinBoxC1Ev() {
  return new QStyleOptionSpinBox();
}

//  QStyleOptionSpinBox::QStyleOptionSpinBox(const QStyleOptionSpinBox
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionSpinBox *ritual_ZN19QStyleOptionSpinBoxC1ERKS_(
    const QStyleOptionSpinBox *other) {
  return new QStyleOptionSpinBox(*other);
}

//  QStyleOptionSpinBox &QStyleOptionSpinBox::operator=(const
//      QStyleOptionSpinBox &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionSpinBox *ritual_ZN19QStyleOptionSpinBoxaSERKS_(
    QStyleOptionSpinBox *self,
    const QStyleOptionSpinBox *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionSpinBox::QStyleOptionSpinBox(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionSpinBox *ritual_ZN19QStyleOptionSpinBoxC1Ei(int version) {
  return new QStyleOptionSpinBox(version);
}

//  QStyleOptionSpinBox::~QStyleOptionSpinBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QStyleOptionSpinBoxD1Ev(QStyleOptionSpinBox *self) {
  delete self;
}

#endif  // QT_CONFIG(spinbox)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(spinbox)

//  reads the data member QAbstractSpinBox::ButtonSymbols
//      QStyleOptionSpinBox::buttonSymbols
extern "C" Q_DECL_EXPORT
QAbstractSpinBox::ButtonSymbols ritual_get_19QStyleOptionSpinBox13buttonSymbols(
    QStyleOptionSpinBox *self) {
  return self->buttonSymbols;
}

//  writes the data member QAbstractSpinBox::ButtonSymbols
//      QStyleOptionSpinBox::buttonSymbols
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionSpinBox13buttonSymbols(
    QStyleOptionSpinBox *self,
    QAbstractSpinBox::ButtonSymbols value) {
  self->buttonSymbols = value;
}

//  reads the data member QAbstractSpinBox::StepEnabled
//      QStyleOptionSpinBox::stepEnabled
extern "C" Q_DECL_EXPORT
int ritual_get_19QStyleOptionSpinBox11stepEnabled(
    QStyleOptionSpinBox *self) {
  return static_cast<int>(self->stepEnabled.toInt());
}

//  writes the data member QAbstractSpinBox::StepEnabled
//      QStyleOptionSpinBox::stepEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionSpinBox11stepEnabled(
    QStyleOptionSpinBox *self,
    int value) {
  self->stepEnabled = QFlags<QAbstractSpinBox::StepEnabledFlag>::fromInt(value);
}

//  reads the data member bool QStyleOptionSpinBox::frame
extern "C" Q_DECL_EXPORT
bool ritual_get_19QStyleOptionSpinBox5frame(QStyleOptionSpinBox *self) {
  return self->frame;
}

//  writes the data member bool QStyleOptionSpinBox::frame
extern "C" Q_DECL_EXPORT
void ritual_set_19QStyleOptionSpinBox5frame(
    QStyleOptionSpinBox *self,
    bool value) {
  self->frame = value;
}

#endif  // QT_CONFIG(spinbox)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(spinbox)

//  the QMetaType of QStyleOptionSpinBox, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionSpinBox() {
  return new QMetaType(QMetaType::fromType<QStyleOptionSpinBox>());
}

#endif  // QT_CONFIG(spinbox)
