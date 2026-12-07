//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpdbreader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpdbreader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpDBReader::IndexItem::~IndexItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QHelpDBReader9IndexItemD1Ev(QHelpDBReader::IndexItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QHelpDBReader::IndexItem::IndexItem()
extern "C" Q_DECL_EXPORT
QHelpDBReader::IndexItem *ritual_ZN13QHelpDBReader9IndexItemC1Ev() {
  return new QHelpDBReader::IndexItem();
}

//  QHelpDBReader::IndexItem::IndexItem(const QHelpDBReader::IndexItem
//      &other)
extern "C" Q_DECL_EXPORT
QHelpDBReader::IndexItem *ritual_ZN13QHelpDBReader9IndexItemC1ERKS0_(
    const QHelpDBReader::IndexItem *other) {
  return new QHelpDBReader::IndexItem(*other);
}

//  reads the data member QString QHelpDBReader::IndexItem::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QHelpDBReader9IndexItem4name(
    QHelpDBReader::IndexItem *self) {
  return new QString(self->name);
}

//  writes the data member QString QHelpDBReader::IndexItem::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader9IndexItem4name(
    QHelpDBReader::IndexItem *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QHelpDBReader::IndexItem::identifier
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QHelpDBReader9IndexItem10identifier(
    QHelpDBReader::IndexItem *self) {
  return new QString(self->identifier);
}

//  writes the data member QString QHelpDBReader::IndexItem::identifier
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader9IndexItem10identifier(
    QHelpDBReader::IndexItem *self,
    const QString *value) {
  self->identifier = *value;
}

//  reads the data member int QHelpDBReader::IndexItem::fileId
extern "C" Q_DECL_EXPORT
int ritual_get_13QHelpDBReader9IndexItem6fileId(
    QHelpDBReader::IndexItem *self) {
  return self->fileId;
}

//  writes the data member int QHelpDBReader::IndexItem::fileId
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader9IndexItem6fileId(
    QHelpDBReader::IndexItem *self,
    int value) {
  self->fileId = value;
}

//  reads the data member QString QHelpDBReader::IndexItem::anchor
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QHelpDBReader9IndexItem6anchor(
    QHelpDBReader::IndexItem *self) {
  return new QString(self->anchor);
}

//  writes the data member QString QHelpDBReader::IndexItem::anchor
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader9IndexItem6anchor(
    QHelpDBReader::IndexItem *self,
    const QString *value) {
  self->anchor = *value;
}

//  reads the data member QStringList
//      QHelpDBReader::IndexItem::filterAttributes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QHelpDBReader9IndexItem16filterAttributes(
    QHelpDBReader::IndexItem *self) {
  return &self->filterAttributes;
}

//  writes the data member QStringList
//      QHelpDBReader::IndexItem::filterAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader9IndexItem16filterAttributes(
    QHelpDBReader::IndexItem *self,
    const QList<QString> *value) {
  self->filterAttributes = *value;
}

//  QList<QHelpDBReader::IndexItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QHelpDBReader::IndexItem> *ritual_list_make_QHelpDBReader__IndexItem() {
  return new QList<QHelpDBReader::IndexItem>();
}

//  void QList<QHelpDBReader::IndexItem>::append(const
//      QHelpDBReader::IndexItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHelpDBReader__IndexItem(
    QList<QHelpDBReader::IndexItem> *self,
    const QHelpDBReader::IndexItem *element) {
  self->append(*element);
}

//  qsizetype QList<QHelpDBReader::IndexItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHelpDBReader__IndexItem(
    const QList<QHelpDBReader::IndexItem> *self) {
  return self->size();
}

//  const QHelpDBReader::IndexItem
//      &QList<QHelpDBReader::IndexItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHelpDBReader::IndexItem *ritual_list_at_QHelpDBReader__IndexItem(
    const QList<QHelpDBReader::IndexItem> *self,
    long long index) {
  return new QHelpDBReader::IndexItem(self->at(index));
}

//  QList<QHelpDBReader::IndexItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHelpDBReader__IndexItem(
    QList<QHelpDBReader::IndexItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpDBReader::IndexItem, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpDBReader_IndexItem() {
  return new QMetaType(QMetaType::fromType<QHelpDBReader::IndexItem>());
}

//  the QMetaType of QList<QHelpDBReader::IndexItem>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHelpDBReader__IndexItem() {
  return new QMetaType(QMetaType::fromType<QList<QHelpDBReader::IndexItem>>());
}

//  the QMetaSequence of QList<QHelpDBReader::IndexItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHelpDBReader__IndexItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHelpDBReader::IndexItem>>());
}
