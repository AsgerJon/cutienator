//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjslist.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjslist.h>
#include <QtCore/qmetatype.h>

//  qsizetype QJSListIndexClamp::clamp(qsizetype start, qsizetype max,
//      qsizetype min)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QJSListIndexClamp5clampExxx(
    qsizetype start,
    qsizetype max,
    qsizetype min) {
  return QJSListIndexClamp::clamp(start, max, min);
}

//  QJSListIndexClamp::QJSListIndexClamp()
extern "C" Q_DECL_EXPORT
QJSListIndexClamp *ritual_ZN17QJSListIndexClampC1Ev() {
  return new QJSListIndexClamp();
}

//  QJSListIndexClamp::QJSListIndexClamp(const QJSListIndexClamp &other)
extern "C" Q_DECL_EXPORT
QJSListIndexClamp *ritual_ZN17QJSListIndexClampC1ERKS_(
    const QJSListIndexClamp *other) {
  return new QJSListIndexClamp(*other);
}

//  QJSListIndexClamp::~QJSListIndexClamp()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QJSListIndexClampD1Ev(QJSListIndexClamp *self) {
  delete self;
}

//  the QMetaType of QJSListIndexClamp, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSListIndexClamp() {
  return new QMetaType(QMetaType::fromType<QJSListIndexClamp>());
}
