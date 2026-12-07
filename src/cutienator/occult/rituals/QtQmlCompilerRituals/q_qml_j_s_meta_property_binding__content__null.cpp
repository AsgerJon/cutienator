//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool operator==(Null a0, Null a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN25QQmlJSMetaPropertyBinding7Content4NullES1_(
    const QQmlJSMetaPropertyBinding::Content::Null *a0,
    const QQmlJSMetaPropertyBinding::Content::Null *a1) {
  return operator==(*a0, *a1);
}

//  bool operator!=(Null a, Null b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN25QQmlJSMetaPropertyBinding7Content4NullES1_(
    const QQmlJSMetaPropertyBinding::Content::Null *a,
    const QQmlJSMetaPropertyBinding::Content::Null *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaPropertyBinding::Content::Null::Null()
extern "C" Q_DECL_EXPORT
QQmlJSMetaPropertyBinding::Content::Null *ritual_ZN25QQmlJSMetaPropertyBinding7Content4NullC1Ev() {
  return new QQmlJSMetaPropertyBinding::Content::Null();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSMetaPropertyBinding::Content::Null::~Null()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlJSMetaPropertyBinding7Content4NullD1Ev(
    QQmlJSMetaPropertyBinding::Content::Null *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaPropertyBinding::Content::Null, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaPropertyBinding_Content_Null() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaPropertyBinding::Content::Null>());
}
