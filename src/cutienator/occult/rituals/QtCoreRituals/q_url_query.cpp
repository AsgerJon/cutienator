//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qurlquery.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_url_query_items and ritual_cute_url_query_set_items, written
//  by hand on 2026-12-06 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qurlquery.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qurl.h>
#include <QtCore/qstring.h>
#include <QtCore/qchar.h>
#include <QtCore/qlist.h>
#include <utility>
#include <QtCore/QString>
#include <QtCore/QList>
#include <QtCore/QFlags>
#include <QtCore/QUrl>

//  QUrlQuery::QUrlQuery()
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryC1Ev() {
  return new QUrlQuery();
}

//  QUrlQuery::QUrlQuery(const QUrl &url)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryC1ERK4QUrl(const QUrl *url) {
  return new QUrlQuery(*url);
}

//  QUrlQuery::QUrlQuery(const QString &queryString)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryC1ERK7QString(const QString *queryString) {
  return new QUrlQuery(*queryString);
}

//  QUrlQuery::QUrlQuery(std::initializer_list<std::pair<QString, QString>>
//      list)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryC1ESt16initializer_listISt4pairI7QStringS2_EE(
    const std::initializer_list<std::pair<QString, QString>> *list) {
  return new QUrlQuery(*list);
}

//  QUrlQuery::QUrlQuery(const QUrlQuery &other)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryC1ERKS_(const QUrlQuery *other) {
  return new QUrlQuery(*other);
}

//  QUrlQuery::QUrlQuery(QUrlQuery &&other)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryC1EOS_(QUrlQuery *other) {
  return new QUrlQuery(std::move(*other));
}

//  QUrlQuery &QUrlQuery::operator=(const QUrlQuery &other)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryaSERKS_(
    QUrlQuery *self,
    const QUrlQuery *other) {
  return &(self->operator=(*other));
}

//  QUrlQuery &QUrlQuery::operator=(QUrlQuery &&other)
extern "C" Q_DECL_EXPORT
QUrlQuery *ritual_ZN9QUrlQueryaSEOS_(QUrlQuery *self, QUrlQuery *other) {
  return &(self->operator=(std::move(*other)));
}

//  QUrlQuery::~QUrlQuery()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQueryD1Ev(QUrlQuery *self) {
  delete self;
}

//  void QUrlQuery::swap(QUrlQuery &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery4swapERS_(QUrlQuery *self, QUrlQuery *other) {
  self->swap(*other);
}

//  bool QUrlQuery::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QUrlQuery7isEmptyEv(const QUrlQuery *self) {
  return self->isEmpty();
}

//  bool QUrlQuery::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QUrlQuery10isDetachedEv(const QUrlQuery *self) {
  return self->isDetached();
}

//  void QUrlQuery::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery5clearEv(QUrlQuery *self) {
  self->clear();
}

//  QString QUrlQuery::query(QUrl::ComponentFormattingOptions encoding) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QUrlQuery5queryE6QFlagsIN4QUrl25ComponentFormattingOptionEE(
    const QUrlQuery *self,
    int encoding) {
  return new QString(
      self->query(
          QFlags<QUrl::ComponentFormattingOption>::fromInt(encoding)));
}

//  void QUrlQuery::setQuery(const QString &queryString)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery8setQueryERK7QString(
    QUrlQuery *self,
    const QString *queryString) {
  self->setQuery(*queryString);
}

//  QString QUrlQuery::toString(QUrl::ComponentFormattingOptions encoding)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QUrlQuery8toStringE6QFlagsIN4QUrl25ComponentFormattingOptionEE(
    const QUrlQuery *self,
    int encoding) {
  return new QString(
      self->toString(
          QFlags<QUrl::ComponentFormattingOption>::fromInt(encoding)));
}

//  void QUrlQuery::setQueryDelimiters(QChar valueDelimiter, QChar
//      pairDelimiter)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery18setQueryDelimitersE5QCharS0_(
    QUrlQuery *self,
    const QChar *valueDelimiter,
    const QChar *pairDelimiter) {
  self->setQueryDelimiters(*valueDelimiter, *pairDelimiter);
}

//  QChar QUrlQuery::queryValueDelimiter() const
extern "C" Q_DECL_EXPORT
QChar *ritual_ZNK9QUrlQuery19queryValueDelimiterEv(const QUrlQuery *self) {
  return new QChar(self->queryValueDelimiter());
}

//  QChar QUrlQuery::queryPairDelimiter() const
extern "C" Q_DECL_EXPORT
QChar *ritual_ZNK9QUrlQuery18queryPairDelimiterEv(const QUrlQuery *self) {
  return new QChar(self->queryPairDelimiter());
}

//  void QUrlQuery::setQueryItems(const QList<std::pair<QString, QString>>
//      &query)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery13setQueryItemsERK5QListISt4pairI7QStringS2_EE(
    QUrlQuery *self,
    const QList<std::pair<QString, QString>> *query) {
  self->setQueryItems(*query);
}

//  QList<std::pair<QString, QString>>
//      QUrlQuery::queryItems(QUrl::ComponentFormattingOptions encoding)
//      const
extern "C" Q_DECL_EXPORT
QList<std::pair<QString, QString>> *ritual_ZNK9QUrlQuery10queryItemsE6QFlagsIN4QUrl25ComponentFormattingOptionEE(
    const QUrlQuery *self,
    int encoding) {
  return new QList<std::pair<QString, QString>>(
      self->queryItems(
          QFlags<QUrl::ComponentFormattingOption>::fromInt(encoding)));
}

//  bool QUrlQuery::hasQueryItem(const QString &key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QUrlQuery12hasQueryItemERK7QString(
    const QUrlQuery *self,
    const QString *key) {
  return self->hasQueryItem(*key);
}

//  void QUrlQuery::addQueryItem(const QString &key, const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery12addQueryItemERK7QStringS2_(
    QUrlQuery *self,
    const QString *key,
    const QString *value) {
  self->addQueryItem(*key, *value);
}

//  void QUrlQuery::removeQueryItem(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery15removeQueryItemERK7QString(
    QUrlQuery *self,
    const QString *key) {
  self->removeQueryItem(*key);
}

//  QString QUrlQuery::queryItemValue(const QString &key,
//      QUrl::ComponentFormattingOptions encoding) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QUrlQuery14queryItemValueERK7QString6QFlagsIN4QUrl25ComponentFormattingOptionEE(
    const QUrlQuery *self,
    const QString *key,
    int encoding) {
  return new QString(
      self->queryItemValue(
          *key,
          QFlags<QUrl::ComponentFormattingOption>::fromInt(encoding)));
}

//  QStringList QUrlQuery::allQueryItemValues(const QString &key,
//      QUrl::ComponentFormattingOptions encoding) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK9QUrlQuery18allQueryItemValuesERK7QString6QFlagsIN4QUrl25ComponentFormattingOptionEE(
    const QUrlQuery *self,
    const QString *key,
    int encoding) {
  return new QList<QString>(
      self->allQueryItemValues(
          *key,
          QFlags<QUrl::ComponentFormattingOption>::fromInt(encoding)));
}

//  void QUrlQuery::removeAllQueryItems(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QUrlQuery19removeAllQueryItemsERK7QString(
    QUrlQuery *self,
    const QString *key) {
  self->removeAllQueryItems(*key);
}

//  char16_t QUrlQuery::defaultQueryValueDelimiter()
extern "C" Q_DECL_EXPORT
char16_t ritual_ZN9QUrlQuery26defaultQueryValueDelimiterEv() {
  return QUrlQuery::defaultQueryValueDelimiter();
}

//  char16_t QUrlQuery::defaultQueryPairDelimiter()
extern "C" Q_DECL_EXPORT
char16_t ritual_ZN9QUrlQuery25defaultQueryPairDelimiterEv() {
  return QUrlQuery::defaultQueryPairDelimiter();
}

//  bool operator==(const QUrlQuery &lhs, const QUrlQuery &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK9QUrlQueryS1_(const QUrlQuery *lhs, const QUrlQuery *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QUrlQuery &lhs, const QUrlQuery &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK9QUrlQueryS1_(const QUrlQuery *lhs, const QUrlQuery *rhs) {
  return operator!=(*lhs, *rhs);
}

//  DataPtr &QUrlQuery::data_ptr()
extern "C" Q_DECL_EXPORT
QUrlQuery::DataPtr *ritual_ZN9QUrlQuery8data_ptrEv(QUrlQuery *self) {
  return &(self->data_ptr());
}

//  a QList<std::pair<QString, QString>> a ritual of QUrlQuery gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QUrlQuery__QList_std_pair_QString_QString(
    QList<std::pair<QString, QString>> *self) {
  delete self;
}

//  QList<std::pair<QString, QString>> QUrlQuery::queryItems(
//      QUrl::ComponentFormattingOptions encoding) const, written by hand on
//  2026-12-06, for QUrlQuery.queryItems: Qt's pairs as one QStringList,
//  each key followed by its value, as a list of std::pair has no cute
//  class and a QStringList has. Python reads it as a cute QStringList,
//  pairs the texts up again, and removes it.
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_url_query_items(
    const QUrlQuery *self,
    int encoding) {
  const QList<std::pair<QString, QString>> items = self->queryItems(
      QFlags<QUrl::ComponentFormattingOption>::fromInt(encoding));
  QStringList *flat = new QStringList();
  flat->reserve(items.size() * 2);
  for (const std::pair<QString, QString> &item : items) {
    flat->append(item.first);
    flat->append(item.second);
  }
  return flat;
}

//  void QUrlQuery::setQueryItems(const QList<std::pair<QString, QString>>
//      &query), written by hand on 2026-12-06, for QUrlQuery.setQueryItems:
//  the pairs handed over as one QStringList, each key followed by its
//  value, made into Qt's list of pairs here. Python makes the QStringList
//  of the pairs it was given, and hands over only an even number of
//  texts; a last text alone would be left out.
extern "C" Q_DECL_EXPORT
void ritual_cute_url_query_set_items(
    QUrlQuery *self,
    const QStringList *flat) {
  QList<std::pair<QString, QString>> items;
  items.reserve(flat->size() / 2);
  for (qsizetype index = 0; index + 1 < flat->size(); index += 2)
    items.append(std::pair<QString, QString>(
        flat->at(index), flat->at(index + 1)));
  self->setQueryItems(items);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUrlQuery, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUrlQuery() {
  return new QMetaType(QMetaType::fromType<QUrlQuery>());
}
