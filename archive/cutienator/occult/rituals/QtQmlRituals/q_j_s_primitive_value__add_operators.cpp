//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>
#include <QtCore/qstring.h>

//  double QJSPrimitiveValue::AddOperators::op(double lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_ZN17QJSPrimitiveValue12AddOperators2opEdd(
    double lhs,
    double rhs) {
  return QJSPrimitiveValue::AddOperators::op(lhs, rhs);
}

//  bool QJSPrimitiveValue::AddOperators::opOverflow(int lhs, int rhs, int
//      *result)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QJSPrimitiveValue12AddOperators10opOverflowEiiPi(
    int lhs,
    int rhs,
    int *result) {
  return QJSPrimitiveValue::AddOperators::opOverflow(lhs, rhs, result);
}

//  QString QJSPrimitiveValue::AddOperators::op(const QString &lhs, const
//      QString &rhs)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QJSPrimitiveValue12AddOperators2opERK7QStringS3_(
    const QString *lhs,
    const QString *rhs) {
  return new QString(QJSPrimitiveValue::AddOperators::op(*lhs, *rhs));
}

//  QJSPrimitiveValue::AddOperators::AddOperators()
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::AddOperators *ritual_ZN17QJSPrimitiveValue12AddOperatorsC1Ev() {
  return new QJSPrimitiveValue::AddOperators();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QJSPrimitiveValue::AddOperators::~AddOperators()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QJSPrimitiveValue12AddOperatorsD1Ev(
    QJSPrimitiveValue::AddOperators *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSPrimitiveValue::AddOperators, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveValue_AddOperators() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveValue::AddOperators>());
}
