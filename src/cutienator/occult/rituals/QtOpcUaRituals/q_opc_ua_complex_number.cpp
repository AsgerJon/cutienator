//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/qopcuacomplexnumber.h, Qt 6.12.0. Changes made here are lost.
#include <QtOpcUa/qopcuacomplexnumber.h>
#include <QtCore/qvariant.h>

//  QOpcUaComplexNumber::QOpcUaComplexNumber()
extern "C" Q_DECL_EXPORT
QOpcUaComplexNumber *ritual_ZN19QOpcUaComplexNumberC1Ev() {
  return new QOpcUaComplexNumber();
}

//  QOpcUaComplexNumber::QOpcUaComplexNumber(const QOpcUaComplexNumber &a0)
extern "C" Q_DECL_EXPORT
QOpcUaComplexNumber *ritual_ZN19QOpcUaComplexNumberC1ERKS_(
    const QOpcUaComplexNumber *a0) {
  return new QOpcUaComplexNumber(*a0);
}

//  QOpcUaComplexNumber::QOpcUaComplexNumber(float real, float imaginary)
extern "C" Q_DECL_EXPORT
QOpcUaComplexNumber *ritual_ZN19QOpcUaComplexNumberC1Eff(
    float real,
    float imaginary) {
  return new QOpcUaComplexNumber(real, imaginary);
}

//  QOpcUaComplexNumber &QOpcUaComplexNumber::operator=(const
//      QOpcUaComplexNumber &a0)
extern "C" Q_DECL_EXPORT
QOpcUaComplexNumber *ritual_ZN19QOpcUaComplexNumberaSERKS_(
    QOpcUaComplexNumber *self,
    const QOpcUaComplexNumber *a0) {
  return &(self->operator=(*a0));
}

//  bool QOpcUaComplexNumber::operator==(const QOpcUaComplexNumber &rhs)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QOpcUaComplexNumbereqERKS_(
    const QOpcUaComplexNumber *self,
    const QOpcUaComplexNumber *rhs) {
  return self->operator==(*rhs);
}

//  QVariant QOpcUaComplexNumber::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK19QOpcUaComplexNumbercv8QVariantEv(
    const QOpcUaComplexNumber *self) {
  return new QVariant(self->operator QVariant());
}

//  QOpcUaComplexNumber::~QOpcUaComplexNumber()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaComplexNumberD1Ev(QOpcUaComplexNumber *self) {
  delete self;
}

//  float QOpcUaComplexNumber::real() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK19QOpcUaComplexNumber4realEv(
    const QOpcUaComplexNumber *self) {
  return self->real();
}

//  void QOpcUaComplexNumber::setReal(float real)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaComplexNumber7setRealEf(
    QOpcUaComplexNumber *self,
    float real) {
  self->setReal(real);
}

//  float QOpcUaComplexNumber::imaginary() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK19QOpcUaComplexNumber9imaginaryEv(
    const QOpcUaComplexNumber *self) {
  return self->imaginary();
}

//  void QOpcUaComplexNumber::setImaginary(float imaginary)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpcUaComplexNumber12setImaginaryEf(
    QOpcUaComplexNumber *self,
    float imaginary) {
  self->setImaginary(imaginary);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaComplexNumber, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaComplexNumber() {
  return new QMetaType(QMetaType::fromType<QOpcUaComplexNumber>());
}
