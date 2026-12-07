//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolortransferfunction_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolortransferfunction_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QColorTransferFunction::QColorTransferFunction()
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunctionC1Ev() {
  return new QColorTransferFunction();
}

//  QColorTransferFunction::QColorTransferFunction(float a, float b, float c,
//      float d, float e, float f, float g)
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunctionC1Efffffff(
    float a,
    float b,
    float c,
    float d,
    float e,
    float f,
    float g) {
  return new QColorTransferFunction(a, b, c, d, e, f, g);
}

//  bool QColorTransferFunction::isGamma() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QColorTransferFunction7isGammaEv(
    const QColorTransferFunction *self) {
  return self->isGamma();
}

//  bool QColorTransferFunction::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QColorTransferFunction10isIdentityEv(
    const QColorTransferFunction *self) {
  return self->isIdentity();
}

//  bool QColorTransferFunction::isSRgb() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QColorTransferFunction6isSRgbEv(
    const QColorTransferFunction *self) {
  return self->isSRgb();
}

//  float QColorTransferFunction::apply(float x) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK22QColorTransferFunction5applyEf(
    const QColorTransferFunction *self,
    float x) {
  return self->apply(x);
}

//  QColorTransferFunction QColorTransferFunction::inverted() const
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZNK22QColorTransferFunction8invertedEv(
    const QColorTransferFunction *self) {
  return new QColorTransferFunction(self->inverted());
}

//  QColorTransferFunction QColorTransferFunction::fromGamma(float gamma)
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunction9fromGammaEf(
    float gamma) {
  return new QColorTransferFunction(
      QColorTransferFunction::fromGamma(
          gamma));
}

//  QColorTransferFunction QColorTransferFunction::fromSRgb()
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunction8fromSRgbEv() {
  return new QColorTransferFunction(QColorTransferFunction::fromSRgb());
}

//  QColorTransferFunction QColorTransferFunction::fromProPhotoRgb()
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunction15fromProPhotoRgbEv() {
  return new QColorTransferFunction(
      QColorTransferFunction::fromProPhotoRgb());
}

//  QColorTransferFunction QColorTransferFunction::fromBt2020()
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunction10fromBt2020Ev() {
  return new QColorTransferFunction(QColorTransferFunction::fromBt2020());
}

//  bool QColorTransferFunction::matches(const QColorTransferFunction &o)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QColorTransferFunction7matchesERKS_(
    const QColorTransferFunction *self,
    const QColorTransferFunction *o) {
  return self->matches(*o);
}

//  bool operator==(const QColorTransferFunction &f1, const
//      QColorTransferFunction &f2)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK22QColorTransferFunctionS1_(
    const QColorTransferFunction *f1,
    const QColorTransferFunction *f2) {
  return operator==(*f1, *f2);
}

//  bool operator!=(const QColorTransferFunction &f1, const
//      QColorTransferFunction &f2)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK22QColorTransferFunctionS1_(
    const QColorTransferFunction *f1,
    const QColorTransferFunction *f2) {
  return operator!=(*f1, *f2);
}

//  QColorTransferFunction::QColorTransferFunction(float a, float b, float c,
//      float d, float e, float f, float g, Hints flags)
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunctionC1Efffffff6QFlagsINS_4HintEE(
    float a,
    float b,
    float c,
    float d,
    float e,
    float f,
    float g,
    int flags) {
  return new QColorTransferFunction(
      a,
      b,
      c,
      d,
      e,
      f,
      g,
      QFlags<QColorTransferFunction::Hint>::fromInt(flags));
}

//  bool QColorTransferFunction::paramCompare(float p1, float p2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QColorTransferFunction12paramCompareEff(float p1, float p2) {
  return QColorTransferFunction::paramCompare(p1, p2);
}

//  void QColorTransferFunction::updateHints() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QColorTransferFunction11updateHintsEv(
    const QColorTransferFunction *self) {
  self->updateHints();
}

//  QColorTransferFunction::~QColorTransferFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QColorTransferFunctionD1Ev(QColorTransferFunction *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QColorTransferFunction::QColorTransferFunction(const
//      QColorTransferFunction &other)
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZN22QColorTransferFunctionC1ERKS_(
    const QColorTransferFunction *other) {
  return new QColorTransferFunction(*other);
}

//  reads the data member float QColorTransferFunction::m_a
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_a(QColorTransferFunction *self) {
  return self->m_a;
}

//  writes the data member float QColorTransferFunction::m_a
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_a(
    QColorTransferFunction *self,
    float value) {
  self->m_a = value;
}

//  reads the data member float QColorTransferFunction::m_b
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_b(QColorTransferFunction *self) {
  return self->m_b;
}

//  writes the data member float QColorTransferFunction::m_b
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_b(
    QColorTransferFunction *self,
    float value) {
  self->m_b = value;
}

//  reads the data member float QColorTransferFunction::m_c
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_c(QColorTransferFunction *self) {
  return self->m_c;
}

//  writes the data member float QColorTransferFunction::m_c
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_c(
    QColorTransferFunction *self,
    float value) {
  self->m_c = value;
}

//  reads the data member float QColorTransferFunction::m_d
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_d(QColorTransferFunction *self) {
  return self->m_d;
}

//  writes the data member float QColorTransferFunction::m_d
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_d(
    QColorTransferFunction *self,
    float value) {
  self->m_d = value;
}

//  reads the data member float QColorTransferFunction::m_e
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_e(QColorTransferFunction *self) {
  return self->m_e;
}

//  writes the data member float QColorTransferFunction::m_e
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_e(
    QColorTransferFunction *self,
    float value) {
  self->m_e = value;
}

//  reads the data member float QColorTransferFunction::m_f
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_f(QColorTransferFunction *self) {
  return self->m_f;
}

//  writes the data member float QColorTransferFunction::m_f
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_f(
    QColorTransferFunction *self,
    float value) {
  self->m_f = value;
}

//  reads the data member float QColorTransferFunction::m_g
extern "C" Q_DECL_EXPORT
float ritual_get_22QColorTransferFunction3m_g(QColorTransferFunction *self) {
  return self->m_g;
}

//  writes the data member float QColorTransferFunction::m_g
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction3m_g(
    QColorTransferFunction *self,
    float value) {
  self->m_g = value;
}

//  reads the data member Hints QColorTransferFunction::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_22QColorTransferFunction7m_flags(
    QColorTransferFunction *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Hints QColorTransferFunction::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_22QColorTransferFunction7m_flags(
    QColorTransferFunction *self,
    int value) {
  self->m_flags = QFlags<QColorTransferFunction::Hint>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorTransferFunction, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorTransferFunction() {
  return new QMetaType(QMetaType::fromType<QColorTransferFunction>());
}
