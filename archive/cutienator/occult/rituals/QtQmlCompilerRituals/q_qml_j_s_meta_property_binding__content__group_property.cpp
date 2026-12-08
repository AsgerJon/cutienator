//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(GroupProperty a, GroupProperty b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content13GroupPropertyES1_(
    const QQmlJSMetaPropertyBinding::Content::GroupProperty *a,
    const QQmlJSMetaPropertyBinding::Content::GroupProperty *b) {
  return operator==(*a, *b);
}

//  bool operator!=(GroupProperty a, GroupProperty b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content13GroupPropertyES1_(
    const QQmlJSMetaPropertyBinding::Content::GroupProperty *a,
    const QQmlJSMetaPropertyBinding::Content::GroupProperty *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::GroupProperty::GroupProperty()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::GroupProperty *ritual_ZN25QQmlJSMetaPropertyBinding7Content13GroupPropertyC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::GroupProperty();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::GroupProperty::~GroupProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content13GroupPropertyD1Ev(
    QQmlJSMetaPropertyBinding::Content::GroupProperty *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::GroupProperty, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_GroupProperty() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::GroupProperty>());
}
