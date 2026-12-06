//  Written by hand: the rituals of Qt's lists of lists that hold no
//  class, as 'QList<QStringList>'. Text and numbers are no class the dev
//  tooling writes a cute class for, so no ritual file of a class holds
//  these, as 'q_bar_data_item.cpp' of QtGraphs holds the rituals of
//  'QList<QList<QBarDataItem>>'. A list held crosses as a value does,
//  by the address of its C++ list. See 'ListExpert.getPlainNested'.
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>

//  QList<QList<QString>>::QList()
extern "C" Q_DECL_EXPORT
QList<QList<QString>> *ritual_list_make_QList_QString() {
  return new QList<QList<QString>>();
}

//  void QList<QList<QString>>::append(const QList<QString> &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QString(
    QList<QList<QString>> *self,
    const QList<QString> *element) {
  self->append(*element);
}

//  qsizetype QList<QList<QString>>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QString(
    const QList<QList<QString>> *self) {
  return self->size();
}

//  const QList<QString> &QList<QList<QString>>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_list_at_QList_QString(
    const QList<QList<QString>> *self,
    long long index) {
  return new QList<QString>(self->at(index));
}

//  QList<QList<QString>>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QString(QList<QList<QString>> *self) {
  delete self;
}

//  The QMetaType of each kind above, as QMetaType::fromType gives it, and
//  its QMetaSequence or QMetaAssociation, as fromContainer gives it
//  (added by hand on 2026-12-06, as MetaTypeExpert writes it for the
//  kinds of a class): Qt knows such a type by its name only once
//  something has registered it.

//  the QMetaType of QList<QList<QString>>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QString() {
  return new QMetaType(QMetaType::fromType<QList<QList<QString>>>());
}

//  the QMetaSequence of QList<QList<QString>>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QString() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QList<QString>>>());
}
