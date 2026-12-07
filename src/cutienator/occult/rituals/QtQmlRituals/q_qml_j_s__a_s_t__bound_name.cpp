//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsast_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJS::AST::BoundName::BoundName(const QString &id, const
//      QQmlJS::SourceLocation &location, TypeAnnotation *typeAnnotation,
//      Type type)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundName *ritual_ZN6QQmlJS3AST9BoundNameC1ERK7QStringRKNS_14SourceLocationEPNS0_14TypeAnnotationENS1_4TypeE(
    const QString *id,
    const QQmlJS::SourceLocation *location,
    QQmlJS::AST::TypeAnnotation *typeAnnotation,
    QQmlJS::AST::BoundName::Type type) {
  return new QQmlJS::AST::BoundName(*id, *location, typeAnnotation, type);
}

//  QQmlJS::AST::BoundName::BoundName()
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundName *ritual_ZN6QQmlJS3AST9BoundNameC1Ev() {
  return new QQmlJS::AST::BoundName();
}

//  bool QQmlJS::AST::BoundName::isInjected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS3AST9BoundName10isInjectedEv(
    const QQmlJS::AST::BoundName *self) {
  return self->isInjected();
}

//  QQmlJS::AST::BoundName::~BoundName()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS3AST9BoundNameD1Ev(QQmlJS::AST::BoundName *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJS::AST::BoundName::BoundName(const QQmlJS::AST::BoundName &other)
extern "C" Q_DECL_EXPORT
QQmlJS::AST::BoundName *ritual_ZN6QQmlJS3AST9BoundNameC1ERKS1_(
    const QQmlJS::AST::BoundName *other) {
  return new QQmlJS::AST::BoundName(*other);
}

//  reads the data member QString QQmlJS::AST::BoundName::id
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QQmlJS3AST9BoundName2id(QQmlJS::AST::BoundName *self) {
  return new QString(self->id);
}

//  writes the data member QString QQmlJS::AST::BoundName::id
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST9BoundName2id(
    QQmlJS::AST::BoundName *self,
    const QString *value) {
  self->id = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJS::AST::BoundName::location
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_6QQmlJS3AST9BoundName8location(
    QQmlJS::AST::BoundName *self) {
  return &self->location;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJS::AST::BoundName::location
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS3AST9BoundName8location(
    QQmlJS::AST::BoundName *self,
    const QQmlJS::SourceLocation *value) {
  self->location = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::AST::BoundName, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_AST_BoundName() {
  return new QMetaType(QMetaType::fromType<QQmlJS::AST::BoundName>());
}
