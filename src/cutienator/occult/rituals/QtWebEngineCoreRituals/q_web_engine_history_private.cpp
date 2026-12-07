//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginehistory_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginehistory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>

//  QWebEngineHistoryPrivate::QWebEngineHistoryPrivate(QtWebEngineCore::WebCo
//      ntentsAdapterClient *client, const ImageProviderUrl
//      &imageProviderUrl)
extern "C" Q_DECL_EXPORT
QWebEngineHistoryPrivate *ritual_ZN24QWebEngineHistoryPrivateC1EPN15QtWebEngineCore24WebContentsAdapterClientERKSt8functionIF4QUrlRKS4_EE(
    QtWebEngineCore::WebContentsAdapterClient *client,
    const QWebEngineHistoryPrivate::ImageProviderUrl *imageProviderUrl) {
  return new QWebEngineHistoryPrivate(client, *imageProviderUrl);
}

//  QWebEngineHistoryPrivate::~QWebEngineHistoryPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWebEngineHistoryPrivateD1Ev(
    QWebEngineHistoryPrivate *self) {
  delete self;
}

//  void QWebEngineHistoryPrivate::updateItems() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK24QWebEngineHistoryPrivate11updateItemsEv(
    const QWebEngineHistoryPrivate *self) {
  self->updateItems();
}

//  QtWebEngineCore::WebContentsAdapter *QWebEngineHistoryPrivate::adapter()
//      const
extern "C" Q_DECL_EXPORT
QtWebEngineCore::WebContentsAdapter *ritual_ZNK24QWebEngineHistoryPrivate7adapterEv(
    const QWebEngineHistoryPrivate *self) {
  return self->adapter();
}

//  QUrl QWebEngineHistoryPrivate::urlOrImageProviderUrl(const QUrl &url)
//      const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK24QWebEngineHistoryPrivate21urlOrImageProviderUrlERK4QUrl(
    const QWebEngineHistoryPrivate *self,
    const QUrl *url) {
  return new QUrl(self->urlOrImageProviderUrl(*url));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtWebEngineCore/qwebenginehistory.h>
#include <QtCore/qlist.h>

//  reads the data member QtWebEngineCore::WebContentsAdapterClient *
//      QWebEngineHistoryPrivate::client
extern "C" Q_DECL_EXPORT
QtWebEngineCore::WebContentsAdapterClient *ritual_get_24QWebEngineHistoryPrivate6client(
    QWebEngineHistoryPrivate *self) {
  return self->client;
}

//  writes the data member QtWebEngineCore::WebContentsAdapterClient *
//      QWebEngineHistoryPrivate::client
extern "C" Q_DECL_EXPORT
void ritual_set_24QWebEngineHistoryPrivate6client(
    QWebEngineHistoryPrivate *self,
    QtWebEngineCore::WebContentsAdapterClient *value) {
  self->client = value;
}

//  reads the data member QList<QWebEngineHistoryItem>
//      QWebEngineHistoryPrivate::items
extern "C" Q_DECL_EXPORT
QList<QWebEngineHistoryItem> *ritual_get_24QWebEngineHistoryPrivate5items(
    QWebEngineHistoryPrivate *self) {
  return &self->items;
}

//  writes the data member QList<QWebEngineHistoryItem>
//      QWebEngineHistoryPrivate::items
extern "C" Q_DECL_EXPORT
void ritual_set_24QWebEngineHistoryPrivate5items(
    QWebEngineHistoryPrivate *self,
    const QList<QWebEngineHistoryItem> *value) {
  self->items = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineHistoryPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineHistoryPrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineHistoryPrivate>());
}
