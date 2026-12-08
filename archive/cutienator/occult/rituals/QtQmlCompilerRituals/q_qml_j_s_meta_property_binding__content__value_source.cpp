//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  bool operator==(ValueSource a, ValueSource b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content11ValueSourceES1_(
    const QQmlJSMetaPropertyBinding::Content::ValueSource *a,
    const QQmlJSMetaPropertyBinding::Content::ValueSource *b) {
  return operator==(*a, *b);
}

//  bool operator!=(ValueSource a, ValueSource b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content11ValueSourceES1_(
    const QQmlJSMetaPropertyBinding::Content::ValueSource *a,
    const QQmlJSMetaPropertyBinding::Content::ValueSource *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::ValueSource::ValueSource()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::ValueSource *ritual_ZN25QQmlJSMetaPropertyBinding7Content11ValueSourceC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::ValueSource();
}

//  reads the data member QString
//      QQmlJSMetaPropertyBinding::Content::ValueSource::typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQmlJSMetaPropertyBinding7Content11ValueSource8typeName(
    QQmlJSMetaPropertyBinding::Content::ValueSource *self) {
  return new QString(self->typeName);
}

//  writes the data member QString
//      QQmlJSMetaPropertyBinding::Content::ValueSource::typeName
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlJSMetaPropertyBinding7Content11ValueSource8typeName(
    QQmlJSMetaPropertyBinding::Content::ValueSource *self,
    const QString *value) {
  self->typeName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::ValueSource::~ValueSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content11ValueSourceD1Ev(
    QQmlJSMetaPropertyBinding::Content::ValueSource *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::ValueSource, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_ValueSource() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::ValueSource>());
}
