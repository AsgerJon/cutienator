//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlFunctionFilterPrivate::ParameterCache::~ParameterCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlFunctionFilterPrivate14ParameterCacheD1Ev(
    QQmlFunctionFilterPrivate::ParameterCache *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qlist.h>

//  QQmlFunctionFilterPrivate::ParameterCache::ParameterCache()
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate::ParameterCache *ritual_ZN25QQmlFunctionFilterPrivate14ParameterCacheC1Ev() {
  return new QQmlFunctionFilterPrivate::ParameterCache();
}

//  QQmlFunctionFilterPrivate::ParameterCache::ParameterCache(const
//      QQmlFunctionFilterPrivate::ParameterCache &other)
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate::ParameterCache *ritual_ZN25QQmlFunctionFilterPrivate14ParameterCacheC1ERKS0_(
    const QQmlFunctionFilterPrivate::ParameterCache *other) {
  return new QQmlFunctionFilterPrivate::ParameterCache(*other);
}

//  reads the data member QVector<ParameterInfo>
//      QQmlFunctionFilterPrivate::ParameterCache::paramsInfo
extern "C" Q_DECL_EXPORT
QList<QQmlFunctionFilterPrivate::ParameterInfo> *ritual_get_25QQmlFunctionFilterPrivate14ParameterCache10paramsInfo(
    QQmlFunctionFilterPrivate::ParameterCache *self) {
  return &self->paramsInfo;
}

//  writes the data member QVector<ParameterInfo>
//      QQmlFunctionFilterPrivate::ParameterCache::paramsInfo
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionFilterPrivate14ParameterCache10paramsInfo(
    QQmlFunctionFilterPrivate::ParameterCache *self,
    const QList<QQmlFunctionFilterPrivate::ParameterInfo> *value) {
  self->paramsInfo = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
