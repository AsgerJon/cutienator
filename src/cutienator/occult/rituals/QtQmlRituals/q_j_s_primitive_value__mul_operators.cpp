//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>

//  double QJSPrimitiveValue::MulOperators::op(double lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_ZN17QJSPrimitiveValue12MulOperators2opEdd(
    double lhs,
    double rhs) {
  return QJSPrimitiveValue::MulOperators::op(lhs, rhs);
}

//  bool QJSPrimitiveValue::MulOperators::opOverflow(int lhs, int rhs, int
//      *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QJSPrimitiveValue12MulOperators10opOverflowEiiPi(
    int lhs,
    int rhs,
    int *result) {
  return QJSPrimitiveValue::MulOperators::opOverflow(lhs, rhs, result);
}

//  QJSPrimitiveValue::MulOperators::MulOperators()
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::MulOperators *ritual_ZN17QJSPrimitiveValue12MulOperatorsC1Ev() {
  return new QJSPrimitiveValue::MulOperators();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QJSPrimitiveValue::MulOperators::~MulOperators()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QJSPrimitiveValue12MulOperatorsD1Ev(
    QJSPrimitiveValue::MulOperators *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSPrimitiveValue::MulOperators, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveValue_MulOperators() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveValue::MulOperators>());
}
