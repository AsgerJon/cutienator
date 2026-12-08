//  Written by dev_tooling.RitualGenerator from the records of QtMultimediaQu
//  ick/6.12.0/QtMultimediaQuick/private/qqmlcontext_source_resolver_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/private/qqmlcontext_source_resolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>

//  QMultimediaPrivate::QQmlContextSourceResolver::QQmlContextSourceResolver(
//      QObject *objectForContext)
extern "C" Q_DECL_EXPORT
QMultimediaPrivate::QQmlContextSourceResolver *ritual_ZN18QMultimediaPrivate25QQmlContextSourceResolverC1EP7QObject(
    QObject *objectForContext) {
  return new QMultimediaPrivate::QQmlContextSourceResolver(objectForContext);
}

//  QUrl QMultimediaPrivate::QQmlContextSourceResolver::resolve(QUrl a0)
//      const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK18QMultimediaPrivate25QQmlContextSourceResolver7resolveE4QUrl(
    const QMultimediaPrivate::QQmlContextSourceResolver *self,
    const QUrl *a0) {
  return new QUrl(self->resolve(*a0));
}

//  QMultimediaPrivate::QQmlContextSourceResolver::~QQmlContextSourceResolver
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QMultimediaPrivate25QQmlContextSourceResolverD1Ev(
    QMultimediaPrivate::QQmlContextSourceResolver *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMultimediaPrivate::QQmlContextSourceResolver::QQmlContextSourceResolver(
//      const QMultimediaPrivate::QQmlContextSourceResolver &other)
extern "C" Q_DECL_EXPORT
QMultimediaPrivate::QQmlContextSourceResolver *ritual_ZN18QMultimediaPrivate25QQmlContextSourceResolverC1ERKS0_(
    const QMultimediaPrivate::QQmlContextSourceResolver *other) {
  return new QMultimediaPrivate::QQmlContextSourceResolver(*other);
}

//  reads the data member const QObject *const
//      QMultimediaPrivate::QQmlContextSourceResolver::m_objectForContext
extern "C" Q_DECL_EXPORT
const QObject *ritual_get_18QMultimediaPrivate25QQmlContextSourceResolver18m_objectForContext(
    QMultimediaPrivate::QQmlContextSourceResolver *self) {
  return self->m_objectForContext;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMultimediaPrivate::QQmlContextSourceResolver, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMultimediaPrivate_QQmlContextSourceResolver() {
  return new QMetaType(QMetaType::fromType<QMultimediaPrivate::QQmlContextSourceResolver>());
}
