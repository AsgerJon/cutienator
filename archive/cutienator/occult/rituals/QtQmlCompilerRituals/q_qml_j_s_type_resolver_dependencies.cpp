//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljstyperesolver_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljstyperesolver_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlJSTypeResolverDependencies::~QQmlJSTypeResolverDependencies()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQmlJSTypeResolverDependenciesD1Ev(
    QQmlJSTypeResolverDependencies *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies()
extern "C" Q_DECL_EXPORT
QQmlJSTypeResolverDependencies *ritual_ZN30QQmlJSTypeResolverDependenciesC1Ev() {
  return new QQmlJSTypeResolverDependencies();
}

//  QQmlJSTypeResolverDependencies::QQmlJSTypeResolverDependencies(const
//      QQmlJSTypeResolverDependencies &other)
extern "C" Q_DECL_EXPORT
QQmlJSTypeResolverDependencies *ritual_ZN30QQmlJSTypeResolverDependenciesC1ERKS_(
    const QQmlJSTypeResolverDependencies *other) {
  return new QQmlJSTypeResolverDependencies(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQmlCompiler/private/qqmljsimporter_p.h>
#include <QtQmlCompiler/private/qqmljsresourcefilemapper_p.h>
#include <QtQmlCompiler/private/qqmljslogger_p.h>

//  reads the data member std::shared_ptr<QQmlJSImporter>
//      QQmlJSTypeResolverDependencies::importer
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlJSImporter> *ritual_get_30QQmlJSTypeResolverDependencies8importer(
    QQmlJSTypeResolverDependencies *self) {
  return new std::shared_ptr<QQmlJSImporter>(self->importer);
}

//  writes the data member std::shared_ptr<QQmlJSImporter>
//      QQmlJSTypeResolverDependencies::importer
extern "C" Q_DECL_EXPORT
void ritual_set_30QQmlJSTypeResolverDependencies8importer(
    QQmlJSTypeResolverDependencies *self,
    const std::shared_ptr<QQmlJSImporter> *value) {
  self->importer = value ? *value : std::shared_ptr<QQmlJSImporter>();
}

//  reads the data member std::shared_ptr<QQmlJSResourceFileMapper>
//      QQmlJSTypeResolverDependencies::mapper
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlJSResourceFileMapper> *ritual_get_30QQmlJSTypeResolverDependencies6mapper(
    QQmlJSTypeResolverDependencies *self) {
  return new std::shared_ptr<QQmlJSResourceFileMapper>(self->mapper);
}

//  writes the data member std::shared_ptr<QQmlJSResourceFileMapper>
//      QQmlJSTypeResolverDependencies::mapper
extern "C" Q_DECL_EXPORT
void ritual_set_30QQmlJSTypeResolverDependencies6mapper(
    QQmlJSTypeResolverDependencies *self,
    const std::shared_ptr<QQmlJSResourceFileMapper> *value) {
  self->mapper = value ? *value : std::shared_ptr<QQmlJSResourceFileMapper>();
}

//  reads the data member std::shared_ptr<QQmlJSLogger>
//      QQmlJSTypeResolverDependencies::logger
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlJSLogger> *ritual_get_30QQmlJSTypeResolverDependencies6logger(
    QQmlJSTypeResolverDependencies *self) {
  return new std::shared_ptr<QQmlJSLogger>(self->logger);
}

//  writes the data member std::shared_ptr<QQmlJSLogger>
//      QQmlJSTypeResolverDependencies::logger
extern "C" Q_DECL_EXPORT
void ritual_set_30QQmlJSTypeResolverDependencies6logger(
    QQmlJSTypeResolverDependencies *self,
    const std::shared_ptr<QQmlJSLogger> *value) {
  self->logger = value ? *value : std::shared_ptr<QQmlJSLogger>();
}

//  a std::shared_ptr<QQmlJSImporter> Python holds (get)
extern "C" Q_DECL_EXPORT
QQmlJSImporter *ritual_get_QQmlJSTypeResolverDependencies__ssp_QQmlJSImporter(
    std::shared_ptr<QQmlJSImporter> *self) {
  return self->get();
}

//  a std::shared_ptr<QQmlJSImporter> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlJSImporter> *ritual_share_QQmlJSTypeResolverDependencies__ssp_QQmlJSImporter(
    QQmlJSImporter *self) {
  return new std::shared_ptr<QQmlJSImporter>(self);
}

//  a std::shared_ptr<QQmlJSImporter> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSTypeResolverDependencies__ssp_QQmlJSImporter(
    std::shared_ptr<QQmlJSImporter> *self) {
  delete self;
}

//  a std::shared_ptr<QQmlJSResourceFileMapper> Python holds (get)
extern "C" Q_DECL_EXPORT
QQmlJSResourceFileMapper *ritual_get_QQmlJSTypeResolverDependencies__ssp_QQmlJSResourceFileMapper(
    std::shared_ptr<QQmlJSResourceFileMapper> *self) {
  return self->get();
}

//  a std::shared_ptr<QQmlJSResourceFileMapper> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlJSResourceFileMapper> *ritual_share_QQmlJSTypeResolverDependencies__ssp_QQmlJSResourceFileMapper(
    QQmlJSResourceFileMapper *self) {
  return new std::shared_ptr<QQmlJSResourceFileMapper>(self);
}

//  a std::shared_ptr<QQmlJSResourceFileMapper> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSTypeResolverDependencies__ssp_QQmlJSResourceFileMapper(
    std::shared_ptr<QQmlJSResourceFileMapper> *self) {
  delete self;
}

//  a std::shared_ptr<QQmlJSLogger> Python holds (get)
extern "C" Q_DECL_EXPORT
QQmlJSLogger *ritual_get_QQmlJSTypeResolverDependencies__ssp_QQmlJSLogger(
    std::shared_ptr<QQmlJSLogger> *self) {
  return self->get();
}

//  a std::shared_ptr<QQmlJSLogger> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlJSLogger> *ritual_share_QQmlJSTypeResolverDependencies__ssp_QQmlJSLogger(
    QQmlJSLogger *self) {
  return new std::shared_ptr<QQmlJSLogger>(self);
}

//  a std::shared_ptr<QQmlJSLogger> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSTypeResolverDependencies__ssp_QQmlJSLogger(
    std::shared_ptr<QQmlJSLogger> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSTypeResolverDependencies, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSTypeResolverDependencies() {
  return new QMetaType(QMetaType::fromType<QQmlJSTypeResolverDependencies>());
}
