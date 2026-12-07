//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjslist.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjslist.h>

//  qsizetype QJSListIndexClamp::clamp(qsizetype start, qsizetype max,
//      qsizetype min)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QJSListIndexClamp5clampExxx(
    qsizetype start,
    qsizetype max,
    qsizetype min) {
  return QJSListIndexClamp::clamp(start, max, min);
}

//  QJSListIndexClamp::~QJSListIndexClamp()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QJSListIndexClampD1Ev(QJSListIndexClamp *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QJSListIndexClamp, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSListIndexClamp() {
  return new QMetaType(QMetaType::fromType<QJSListIndexClamp>());
}
