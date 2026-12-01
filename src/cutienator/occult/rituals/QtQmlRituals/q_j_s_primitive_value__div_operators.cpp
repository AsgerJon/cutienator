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
