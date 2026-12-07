//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>

//  double QJSPrimitiveValue::DivOperators::op(double lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_ZN17QJSPrimitiveValue12DivOperators2opEdd(
    double lhs,
    double rhs) {
  return QJSPrimitiveValue::DivOperators::op(lhs, rhs);
}

//  bool QJSPrimitiveValue::DivOperators::opOverflow(int a0, int a1, int *a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QJSPrimitiveValue12DivOperators10opOverflowEiiPi(
    int a0,
    int a1,
    int *a2) {
  return QJSPrimitiveValue::DivOperators::opOverflow(a0, a1, a2);
}

//  QJSPrimitiveValue::DivOperators::DivOperators()
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::DivOperators *ritual_ZN17QJSPrimitiveValue12DivOperatorsC1Ev() {
  return new QJSPrimitiveValue::DivOperators();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QJSPrimitiveValue::DivOperators::~DivOperators()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QJSPrimitiveValue12DivOperatorsD1Ev(
    QJSPrimitiveValue::DivOperators *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSPrimitiveValue::DivOperators, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveValue_DivOperators() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveValue::DivOperators>());
}
