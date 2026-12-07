//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginecookiestore_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginecookiestore_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qnetworkcookie.h>
#include <QtCore/qurl.h>

//  QWebEngineCookieStorePrivate::CookieData::CookieData()
extern "C" Q_DECL_EXPORT
QWebEngineCookieStorePrivate::CookieData *ritual_ZN28QWebEngineCookieStorePrivate10CookieDataC1Ev() {
  return new QWebEngineCookieStorePrivate::CookieData();
}

//  reads the data member bool
//      QWebEngineCookieStorePrivate::CookieData::wasDelete
extern "C" Q_DECL_EXPORT
bool ritual_get_28QWebEngineCookieStorePrivate10CookieData9wasDelete(
    QWebEngineCookieStorePrivate::CookieData *self) {
  return self->wasDelete;
}

//  writes the data member bool
//      QWebEngineCookieStorePrivate::CookieData::wasDelete
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate10CookieData9wasDelete(
    QWebEngineCookieStorePrivate::CookieData *self,
    bool value) {
  self->wasDelete = value;
}

//  reads the data member QNetworkCookie
//      QWebEngineCookieStorePrivate::CookieData::cookie
extern "C" Q_DECL_EXPORT
QNetworkCookie *ritual_get_28QWebEngineCookieStorePrivate10CookieData6cookie(
    QWebEngineCookieStorePrivate::CookieData *self) {
  return &self->cookie;
}

//  writes the data member QNetworkCookie
//      QWebEngineCookieStorePrivate::CookieData::cookie
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate10CookieData6cookie(
    QWebEngineCookieStorePrivate::CookieData *self,
    const QNetworkCookie *value) {
  self->cookie = *value;
}

//  reads the data member QUrl
//      QWebEngineCookieStorePrivate::CookieData::origin
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_28QWebEngineCookieStorePrivate10CookieData6origin(
    QWebEngineCookieStorePrivate::CookieData *self) {
  return &self->origin;
}

//  writes the data member QUrl
//      QWebEngineCookieStorePrivate::CookieData::origin
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate10CookieData6origin(
    QWebEngineCookieStorePrivate::CookieData *self,
    const QUrl *value) {
  self->origin = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QWebEngineCookieStorePrivate::CookieData>::QList()
extern "C" Q_DECL_EXPORT
QList<QWebEngineCookieStorePrivate::CookieData> *ritual_list_make_QWebEngineCookieStorePrivate__CookieData() {
  return new QList<QWebEngineCookieStorePrivate::CookieData>();
}

//  void QList<QWebEngineCookieStorePrivate::CookieData>::append(const
//      QWebEngineCookieStorePrivate::CookieData &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWebEngineCookieStorePrivate__CookieData(
    QList<QWebEngineCookieStorePrivate::CookieData> *self,
    const QWebEngineCookieStorePrivate::CookieData *element) {
  self->append(*element);
}

//  qsizetype QList<QWebEngineCookieStorePrivate::CookieData>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWebEngineCookieStorePrivate__CookieData(
    const QList<QWebEngineCookieStorePrivate::CookieData> *self) {
  return self->size();
}

//  const QWebEngineCookieStorePrivate::CookieData
//      &QList<QWebEngineCookieStorePrivate::CookieData>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QWebEngineCookieStorePrivate::CookieData *ritual_list_at_QWebEngineCookieStorePrivate__CookieData(
    const QList<QWebEngineCookieStorePrivate::CookieData> *self,
    long long index) {
  return new QWebEngineCookieStorePrivate::CookieData(self->at(index));
}

//  QList<QWebEngineCookieStorePrivate::CookieData>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWebEngineCookieStorePrivate__CookieData(
    QList<QWebEngineCookieStorePrivate::CookieData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QWebEngineCookieStorePrivate::CookieData::~CookieData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate10CookieDataD1Ev(
    QWebEngineCookieStorePrivate::CookieData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineCookieStorePrivate::CookieData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineCookieStorePrivate_CookieData() {
  return new QMetaType(QMetaType::fromType<QWebEngineCookieStorePrivate::CookieData>());
}

//  the QMetaType of QList<QWebEngineCookieStorePrivate::CookieData>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWebEngineCookieStorePrivate__CookieData() {
  return new QMetaType(QMetaType::fromType<QList<QWebEngineCookieStorePrivate::CookieData>>());
}

//  the QMetaSequence of QList<QWebEngineCookieStorePrivate::CookieData>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWebEngineCookieStorePrivate__CookieData() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWebEngineCookieStorePrivate::CookieData>>());
}
