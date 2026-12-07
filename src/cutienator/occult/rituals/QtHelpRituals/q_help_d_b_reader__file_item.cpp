//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/6.12.0/QtHelp/private/qhelpdbreader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtHelp/QtHelp>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qhelpdbreader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHelpDBReader::FileItem::~FileItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QHelpDBReader8FileItemD1Ev(QHelpDBReader::FileItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QHelpDBReader::FileItem::FileItem()
extern "C" Q_DECL_EXPORT
QHelpDBReader::FileItem *ritual_ZN13QHelpDBReader8FileItemC1Ev() {
  return new QHelpDBReader::FileItem();
}

//  QHelpDBReader::FileItem::FileItem(const QHelpDBReader::FileItem &other)
extern "C" Q_DECL_EXPORT
QHelpDBReader::FileItem *ritual_ZN13QHelpDBReader8FileItemC1ERKS0_(
    const QHelpDBReader::FileItem *other) {
  return new QHelpDBReader::FileItem(*other);
}

//  reads the data member QString QHelpDBReader::FileItem::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QHelpDBReader8FileItem4name(
    QHelpDBReader::FileItem *self) {
  return new QString(self->name);
}

//  writes the data member QString QHelpDBReader::FileItem::name
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader8FileItem4name(
    QHelpDBReader::FileItem *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString QHelpDBReader::FileItem::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QHelpDBReader8FileItem5title(
    QHelpDBReader::FileItem *self) {
  return new QString(self->title);
}

//  writes the data member QString QHelpDBReader::FileItem::title
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader8FileItem5title(
    QHelpDBReader::FileItem *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member QStringList
//      QHelpDBReader::FileItem::filterAttributes
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QHelpDBReader8FileItem16filterAttributes(
    QHelpDBReader::FileItem *self) {
  return &self->filterAttributes;
}

//  writes the data member QStringList
//      QHelpDBReader::FileItem::filterAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_13QHelpDBReader8FileItem16filterAttributes(
    QHelpDBReader::FileItem *self,
    const QList<QString> *value) {
  self->filterAttributes = *value;
}

//  QList<QHelpDBReader::FileItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QHelpDBReader::FileItem> *ritual_list_make_QHelpDBReader__FileItem() {
  return new QList<QHelpDBReader::FileItem>();
}

//  void QList<QHelpDBReader::FileItem>::append(const QHelpDBReader::FileItem
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHelpDBReader__FileItem(
    QList<QHelpDBReader::FileItem> *self,
    const QHelpDBReader::FileItem *element) {
  self->append(*element);
}

//  qsizetype QList<QHelpDBReader::FileItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHelpDBReader__FileItem(
    const QList<QHelpDBReader::FileItem> *self) {
  return self->size();
}

//  const QHelpDBReader::FileItem
//      &QList<QHelpDBReader::FileItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHelpDBReader::FileItem *ritual_list_at_QHelpDBReader__FileItem(
    const QList<QHelpDBReader::FileItem> *self,
    long long index) {
  return new QHelpDBReader::FileItem(self->at(index));
}

//  QList<QHelpDBReader::FileItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHelpDBReader__FileItem(
    QList<QHelpDBReader::FileItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpDBReader::FileItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpDBReader_FileItem() {
  return new QMetaType(QMetaType::fromType<QHelpDBReader::FileItem>());
}

//  the QMetaType of QList<QHelpDBReader::FileItem>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHelpDBReader__FileItem() {
  return new QMetaType(QMetaType::fromType<QList<QHelpDBReader::FileItem>>());
}

//  the QMetaSequence of QList<QHelpDBReader::FileItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHelpDBReader__FileItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHelpDBReader::FileItem>>());
}
