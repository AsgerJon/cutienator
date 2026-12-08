//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpdbreader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpdbreader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpDBReader::ContentsItem::~ContentsItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QHelpDBReader12ContentsItemD1Ev(
    QHelpDBReader::ContentsItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QHelpDBReader::ContentsItem::ContentsItem()
extern "C" Q_DECL_EXPORT
QHelpDBReader::ContentsItem *ritual_ZN13QHelpDBReader12ContentsItemC1Ev() {
  return new QHelpDBReader::ContentsItem();
}

//  QHelpDBReader::ContentsItem::ContentsItem(const
//      QHelpDBReader::ContentsItem &other)
extern "C" Q_DECL_EXPORT
QHelpDBReader::ContentsItem *ritual_ZN13QHelpDBReader12ContentsItemC1ERKS0_(
    const QHelpDBReader::ContentsItem *other) {
  return new QHelpDBReader::ContentsItem(*other);
}

//  reads the data member QByteArray QHelpDBReader::ContentsItem::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QHelpDBReader12ContentsItem4data(
    QHelpDBReader::ContentsItem *self) {
  return &self->data;
}

//  writes the data member QByteArray QHelpDBReader::ContentsItem::data
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader12ContentsItem4data(
    QHelpDBReader::ContentsItem *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QStringList
//      QHelpDBReader::ContentsItem::filterAttributes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QHelpDBReader12ContentsItem16filterAttributes(
    QHelpDBReader::ContentsItem *self) {
  return &self->filterAttributes;
}

//  writes the data member QStringList
//      QHelpDBReader::ContentsItem::filterAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader12ContentsItem16filterAttributes(
    QHelpDBReader::ContentsItem *self,
    const QList<QString> *value) {
  self->filterAttributes = *value;
}

//  QList<QHelpDBReader::ContentsItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QHelpDBReader::ContentsItem> *ritual_list_make_QHelpDBReader__ContentsItem() {
  return new QList<QHelpDBReader::ContentsItem>();
}

//  void QList<QHelpDBReader::ContentsItem>::append(const
//      QHelpDBReader::ContentsItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHelpDBReader__ContentsItem(
    QList<QHelpDBReader::ContentsItem> *self,
    const QHelpDBReader::ContentsItem *element) {
  self->append(*element);
}

//  qsizetype QList<QHelpDBReader::ContentsItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHelpDBReader__ContentsItem(
    const QList<QHelpDBReader::ContentsItem> *self) {
  return self->size();
}

//  const QHelpDBReader::ContentsItem
//      &QList<QHelpDBReader::ContentsItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHelpDBReader::ContentsItem *ritual_list_at_QHelpDBReader__ContentsItem(
    const QList<QHelpDBReader::ContentsItem> *self,
    long long index) {
  return new QHelpDBReader::ContentsItem(self->at(index));
}

//  QList<QHelpDBReader::ContentsItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHelpDBReader__ContentsItem(
    QList<QHelpDBReader::ContentsItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpDBReader::ContentsItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpDBReader_ContentsItem() {
  return new QMetaType(QMetaType::fromType<QHelpDBReader::ContentsItem>());
}

//  the QMetaType of QList<QHelpDBReader::ContentsItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHelpDBReader__ContentsItem() {
  return new QMetaType(QMetaType::fromType<QList<QHelpDBReader::ContentsItem>>());
}

//  the QMetaSequence of QList<QHelpDBReader::ContentsItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHelpDBReader__ContentsItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHelpDBReader::ContentsItem>>());
}
