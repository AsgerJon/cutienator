//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QQmlJSScope::QmlIRCompatibilityBindingData::QmlIRCompatibilityBindingData
//      ()
extern "C" Q_DECL_EXPORT
QQmlJSScope::QmlIRCompatibilityBindingData *ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataC1Ev() {
  return new QQmlJSScope::QmlIRCompatibilityBindingData();
}

//  QQmlJSScope::QmlIRCompatibilityBindingData::QmlIRCompatibilityBindingData
//      (const QString &name, quint32 offset)
extern "C" Q_DECL_EXPORT
QQmlJSScope::QmlIRCompatibilityBindingData *ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataC1ERK7QStringj(
    const QString *name,
    quint32 offset) {
  return new QQmlJSScope::QmlIRCompatibilityBindingData(*name, offset);
}

//  reads the data member QString
//      QQmlJSScope::QmlIRCompatibilityBindingData::propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope29QmlIRCompatibilityBindingData12propertyName(
    QQmlJSScope::QmlIRCompatibilityBindingData *self) {
  return new QString(self->propertyName);
}

//  writes the data member QString
//      QQmlJSScope::QmlIRCompatibilityBindingData::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope29QmlIRCompatibilityBindingData12propertyName(
    QQmlJSScope::QmlIRCompatibilityBindingData *self,
    const QString *value) {
  self->propertyName = *value;
}

//  reads the data member quint32
//      QQmlJSScope::QmlIRCompatibilityBindingData::sourceLocationOffset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QQmlJSScope29QmlIRCompatibilityBindingData20sourceLocationOffset(
    QQmlJSScope::QmlIRCompatibilityBindingData *self) {
  return self->sourceLocationOffset;
}

//  writes the data member quint32
//      QQmlJSScope::QmlIRCompatibilityBindingData::sourceLocationOffset
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope29QmlIRCompatibilityBindingData20sourceLocationOffset(
    QQmlJSScope::QmlIRCompatibilityBindingData *self,
    quint32 value) {
  self->sourceLocationOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQmlJSScope::QmlIRCompatibilityBindingData>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSScope::QmlIRCompatibilityBindingData> *ritual_list_make_QQmlJSScope__QmlIRCompatibilityBindingData() {
  return new QList<QQmlJSScope::QmlIRCompatibilityBindingData>();
}

//  void QList<QQmlJSScope::QmlIRCompatibilityBindingData>::append(const
//      QQmlJSScope::QmlIRCompatibilityBindingData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSScope__QmlIRCompatibilityBindingData(
    QList<QQmlJSScope::QmlIRCompatibilityBindingData> *self,
    const QQmlJSScope::QmlIRCompatibilityBindingData *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSScope::QmlIRCompatibilityBindingData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSScope__QmlIRCompatibilityBindingData(
    const QList<QQmlJSScope::QmlIRCompatibilityBindingData> *self) {
  return self->size();
}

//  const QQmlJSScope::QmlIRCompatibilityBindingData
//      &QList<QQmlJSScope::QmlIRCompatibilityBindingData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlJSScope::QmlIRCompatibilityBindingData *ritual_list_at_QQmlJSScope__QmlIRCompatibilityBindingData(
    const QList<QQmlJSScope::QmlIRCompatibilityBindingData> *self,
    long long index) {
  return new QQmlJSScope::QmlIRCompatibilityBindingData(self->at(index));
}

//  QList<QQmlJSScope::QmlIRCompatibilityBindingData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSScope__QmlIRCompatibilityBindingData(
    QList<QQmlJSScope::QmlIRCompatibilityBindingData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSScope::QmlIRCompatibilityBindingData::~QmlIRCompatibilityBindingDat
//      a()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope29QmlIRCompatibilityBindingDataD1Ev(
    QQmlJSScope::QmlIRCompatibilityBindingData *self) {
  delete self;
}
