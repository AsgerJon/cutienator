//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvganimatedproperty_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvganimatedproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/QList>

//  A QSvgAnimatedPropertyFloat that Python can take functions over in. Every QSvgAnimatedPropertyFloat
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgAnimatedPropertyFloatCall0)(const void *, uint, qreal, int *);
class CuteQSvgAnimatedPropertyFloat : public QSvgAnimatedPropertyFloat {
public:
  using QSvgAnimatedPropertyFloat::QSvgAnimatedPropertyFloat;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK28QSvgAbstractAnimatedProperty11interpolateEjd")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QSvgAnimatedPropertyFloat::interpolate(uint index, qreal t)
  //      const
  void interpolate(uint index, qreal t) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgAnimatedPropertyFloatCall0 call = reinterpret_cast<CuteQSvgAnimatedPropertyFloatCall0>(taken[0]);
      call(this, index, t, &handled);
      if (handled) return;
    }
    QSvgAnimatedPropertyFloat::interpolate(index, t);
  }
};

//  QSvgAnimatedPropertyFloat::QSvgAnimatedPropertyFloat(const QString &name)
extern "C" Q_DECL_EXPORT
QSvgAnimatedPropertyFloat *ritual_ZN25QSvgAnimatedPropertyFloatC1ERK7QString(
    const QString *name) {
  return new CuteQSvgAnimatedPropertyFloat(*name);
}

//  QSvgAnimatedPropertyFloat::~QSvgAnimatedPropertyFloat()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSvgAnimatedPropertyFloatD1Ev(
    QSvgAnimatedPropertyFloat *self) {
  delete self;
}

//  void QSvgAnimatedPropertyFloat::setValues(const QList<qreal> &values)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSvgAnimatedPropertyFloat9setValuesERK5QListIdE(
    QSvgAnimatedPropertyFloat *self,
    const QList<qreal> *values) {
  self->setValues(*values);
}

//  void QSvgAnimatedPropertyFloat::appendValue(const qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QSvgAnimatedPropertyFloat11appendValueEd(
    QSvgAnimatedPropertyFloat *self,
    qreal value) {
  self->appendValue(value);
}

//  QList<qreal> QSvgAnimatedPropertyFloat::values() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZNK25QSvgAnimatedPropertyFloat6valuesEv(
    const QSvgAnimatedPropertyFloat *self) {
  return new QList<qreal>(self->values());
}

//  void QSvgAnimatedPropertyFloat::interpolate(uint index, qreal t) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QSvgAnimatedPropertyFloat11interpolateEjd(
    const QSvgAnimatedPropertyFloat *self,
    uint index,
    qreal t) {
  self->interpolate(index, t);
}

//  a Python function taken by a CuteQSvgAnimatedPropertyFloat, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgAnimatedPropertyFloat(
    QSvgAnimatedPropertyFloat *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgAnimatedPropertyFloat *>(self)->take(key, call);
}

//  void QSvgAnimatedPropertyFloat::interpolate(uint index, qreal t) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK25QSvgAnimatedPropertyFloat11interpolateEjd(
    const QSvgAnimatedPropertyFloat *self,
    uint index,
    qreal t) {
  self->QSvgAnimatedPropertyFloat::interpolate(index, t);
}

//  a QList<qreal> a ritual of QSvgAnimatedPropertyFloat gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSvgAnimatedPropertyFloat__QList_qreal(QList<qreal> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<qreal> QSvgAnimatedPropertyFloat::m_values
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_25QSvgAnimatedPropertyFloat8m_values(
    QSvgAnimatedPropertyFloat *self) {
  return &self->m_values;
}

//  writes the data member QList<qreal> QSvgAnimatedPropertyFloat::m_values
extern "C" Q_DECL_EXPORT
void ritual_set_25QSvgAnimatedPropertyFloat8m_values(
    QSvgAnimatedPropertyFloat *self,
    const QList<double> *value) {
  self->m_values = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgAnimatedPropertyFloat, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgAnimatedPropertyFloat() {
  return new QMetaType(QMetaType::fromType<QSvgAnimatedPropertyFloat>());
}
