//  Written by hand: the rituals of Qt's QStringList, its list of text.
//  Text is no class the dev tooling writes a cute class for, so no
//  ritual file of a class holds these, as 'q_url.cpp' holds the rituals
//  of the list of QUrl.
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>

//  QList<QString>::QList()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_list_make_QString() {
  return new QList<QString>();
}

//  void QList<QString>::append(const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QString(QList<QString> *self, const QString *element) {
  self->append(*element);
}

//  qsizetype QList<QString>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QString(const QList<QString> *self) {
  return self->size();
}

//  const QString &QList<QString>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QString *ritual_list_at_QString(
    const QList<QString> *self,
    long long index) {
  return new QString(self->at(index));
}

//  QList<QString>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QString(QList<QString> *self) {
  delete self;
}

//  The QMetaType of each kind above, as QMetaType::fromType gives it, and
//  its QMetaSequence or QMetaAssociation, as fromContainer gives it
//  (added by hand on 2026-12-06, as MetaTypeExpert writes it for the
//  kinds of a class): Qt knows such a type by its name only once
//  something has registered it.

//  the QMetaType of QList<QString>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QString() {
  return new QMetaType(QMetaType::fromType<QList<QString>>());
}

//  the QMetaSequence of QList<QString>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QString() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QString>>());
}
