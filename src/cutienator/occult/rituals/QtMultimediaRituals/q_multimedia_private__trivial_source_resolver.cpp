//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_source_resolver_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmultimedia_source_resolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>

//  QMultimediaPrivate::TrivialSourceResolver::~TrivialSourceResolver()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QMultimediaPrivate21TrivialSourceResolverD1Ev(
    QMultimediaPrivate::TrivialSourceResolver *self) {
  delete self;
}

//  QUrl QMultimediaPrivate::TrivialSourceResolver::resolve(QUrl a0) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK18QMultimediaPrivate21TrivialSourceResolver7resolveE4QUrl(
    const QMultimediaPrivate::TrivialSourceResolver *self,
    const QUrl *a0) {
  return new QUrl(self->resolve(*a0));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMultimediaPrivate::TrivialSourceResolver::TrivialSourceResolver()
extern "C" Q_DECL_EXPORT
QMultimediaPrivate::TrivialSourceResolver *ritual_ZN18QMultimediaPrivate21TrivialSourceResolverC1Ev() {
  return new QMultimediaPrivate::TrivialSourceResolver();
}

//  QMultimediaPrivate::TrivialSourceResolver::TrivialSourceResolver(const
//      QMultimediaPrivate::TrivialSourceResolver &other)
extern "C" Q_DECL_EXPORT
QMultimediaPrivate::TrivialSourceResolver *ritual_ZN18QMultimediaPrivate21TrivialSourceResolverC1ERKS0_(
    const QMultimediaPrivate::TrivialSourceResolver *other) {
  return new QMultimediaPrivate::TrivialSourceResolver(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMultimediaPrivate::TrivialSourceResolver, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMultimediaPrivate_TrivialSourceResolver() {
  return new QMetaType(QMetaType::fromType<QMultimediaPrivate::TrivialSourceResolver>());
}
