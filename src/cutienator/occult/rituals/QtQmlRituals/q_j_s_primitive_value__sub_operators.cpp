//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>

//  double QJSPrimitiveValue::SubOperators::op(double lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_ZN17QJSPrimitiveValue12SubOperators2opEdd(
    double lhs,
    double rhs) {
  return QJSPrimitiveValue::SubOperators::op(lhs, rhs);
}

//  bool QJSPrimitiveValue::SubOperators::opOverflow(int lhs, int rhs, int
//      *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QJSPrimitiveValue12SubOperators10opOverflowEiiPi(
    int lhs,
    int rhs,
    int *result) {
  return QJSPrimitiveValue::SubOperators::opOverflow(lhs, rhs, result);
}

//  QJSPrimitiveValue::SubOperators::SubOperators()
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::SubOperators *ritual_ZN17QJSPrimitiveValue12SubOperatorsC1Ev() {
  return new QJSPrimitiveValue::SubOperators();
}
