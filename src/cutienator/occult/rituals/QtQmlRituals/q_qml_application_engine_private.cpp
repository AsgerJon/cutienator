//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlapplicationengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlapplicationengine.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlapplicationengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>

//  QQmlApplicationEngine *QQmlApplicationEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlApplicationEngine *ritual_ZN28QQmlApplicationEnginePrivate6q_funcEv(
    QQmlApplicationEnginePrivate *self) {
  return self->q_func();
}

//  const QQmlApplicationEngine *QQmlApplicationEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlApplicationEngine *ritual_ZNK28QQmlApplicationEnginePrivate6q_funcEv(
    const QQmlApplicationEnginePrivate *self) {
  return self->q_func();
}

//  QQmlApplicationEnginePrivate::QQmlApplicationEnginePrivate()
extern "C" Q_DECL_EXPORT
QQmlApplicationEnginePrivate *ritual_ZN28QQmlApplicationEnginePrivateC1Ev() {
  return new QQmlApplicationEnginePrivate();
}

//  QQmlApplicationEnginePrivate::~QQmlApplicationEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivateD1Ev(
    QQmlApplicationEnginePrivate *self) {
  delete self;
}

//  void QQmlApplicationEnginePrivate::ensureInitialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate17ensureInitializedEv(
    QQmlApplicationEnginePrivate *self) {
  self->ensureInitialized();
}

//  void QQmlApplicationEnginePrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate4initEv(
    QQmlApplicationEnginePrivate *self) {
  self->init();
}

//  void QQmlApplicationEnginePrivate::cleanUp()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate7cleanUpEv(
    QQmlApplicationEnginePrivate *self) {
  self->cleanUp();
}

//  void QQmlApplicationEnginePrivate::startLoad(const QUrl &url, const
//      QByteArray &data, bool dataFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate9startLoadERK4QUrlRK10QByteArrayb(
    QQmlApplicationEnginePrivate *self,
    const QUrl *url,
    const QByteArray *data,
    bool dataFlag) {
  self->startLoad(*url, *data, dataFlag);
}

//  void QQmlApplicationEnginePrivate::startLoad(QAnyStringView uri,
//      QAnyStringView type)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate9startLoadE14QAnyStringViewS0_(
    QQmlApplicationEnginePrivate *self,
    const QString *uri,
    const QString *type) {
  self->startLoad(QAnyStringView(*uri), QAnyStringView(*type));
}

//  void QQmlApplicationEnginePrivate::_q_loadTranslations()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate19_q_loadTranslationsEv(
    QQmlApplicationEnginePrivate *self) {
  self->_q_loadTranslations();
}

//  void QQmlApplicationEnginePrivate::finishLoad(QQmlComponent *component)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate10finishLoadEP13QQmlComponent(
    QQmlApplicationEnginePrivate *self,
    QQmlComponent *component) {
  self->finishLoad(component);
}

//  void QQmlApplicationEnginePrivate::ensureLoadingFinishes(QQmlComponent
//      *component)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate21ensureLoadingFinishesEP13QQmlComponent(
    QQmlApplicationEnginePrivate *self,
    QQmlComponent *component) {
  self->ensureLoadingFinishes(component);
}

//  void QQmlApplicationEnginePrivate::updateTranslationDirectory(const QUrl
//      &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQmlApplicationEnginePrivate26updateTranslationDirectoryERK4QUrl(
    QQmlApplicationEnginePrivate *self,
    const QUrl *url) {
  self->updateTranslationDirectory(*url);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobject.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QList<QObject *>
//      QQmlApplicationEnginePrivate::objects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_28QQmlApplicationEnginePrivate7objects(
    QQmlApplicationEnginePrivate *self) {
  return &self->objects;
}

//  writes the data member QList<QObject *>
//      QQmlApplicationEnginePrivate::objects
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlApplicationEnginePrivate7objects(
    QQmlApplicationEnginePrivate *self,
    const QList<QObject *> *value) {
  self->objects = *value;
}

//  reads the data member QVariantMap
//      QQmlApplicationEnginePrivate::initialProperties
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_28QQmlApplicationEnginePrivate17initialProperties(
    QQmlApplicationEnginePrivate *self) {
  return &self->initialProperties;
}

//  writes the data member QVariantMap
//      QQmlApplicationEnginePrivate::initialProperties
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlApplicationEnginePrivate17initialProperties(
    QQmlApplicationEnginePrivate *self,
    const QMap<QString, QVariant> *value) {
  self->initialProperties = *value;
}

//  reads the data member QStringList
//      QQmlApplicationEnginePrivate::extraFileSelectors
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_28QQmlApplicationEnginePrivate18extraFileSelectors(
    QQmlApplicationEnginePrivate *self) {
  return &self->extraFileSelectors;
}

//  writes the data member QStringList
//      QQmlApplicationEnginePrivate::extraFileSelectors
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlApplicationEnginePrivate18extraFileSelectors(
    QQmlApplicationEnginePrivate *self,
    const QList<QString> *value) {
  self->extraFileSelectors = *value;
}

//  reads the data member QString
//      QQmlApplicationEnginePrivate::translationsDirectory
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QQmlApplicationEnginePrivate21translationsDirectory(
    QQmlApplicationEnginePrivate *self) {
  return new QString(self->translationsDirectory);
}

//  writes the data member QString
//      QQmlApplicationEnginePrivate::translationsDirectory
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlApplicationEnginePrivate21translationsDirectory(
    QQmlApplicationEnginePrivate *self,
    const QString *value) {
  self->translationsDirectory = *value;
}

//  reads the data member bool QQmlApplicationEnginePrivate::isInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQmlApplicationEnginePrivate13isInitialized(
    QQmlApplicationEnginePrivate *self) {
  return self->isInitialized;
}

//  writes the data member bool QQmlApplicationEnginePrivate::isInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlApplicationEnginePrivate13isInitialized(
    QQmlApplicationEnginePrivate *self,
    bool value) {
  self->isInitialized = value;
}
