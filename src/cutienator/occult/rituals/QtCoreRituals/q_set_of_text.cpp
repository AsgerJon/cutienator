//  Written by hand on 2026-12-02: the rituals of Qt's QSet<QString>, its
//  set of text, made as those of QStringList are ('q_string_list.cpp'):
//  text is no class the dev tooling writes a cute class for, so no
//  ritual file of a class holds these. A set has no places: the element
//  at a place is the one its iteration reaches there.
#include <QtCore/qset.h>
#include <iterator>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QSet<QString>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_qset_make_QString() {
  return new QSet<QString>();
}

//  void QSet<QString>::insert(const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QString(QSet<QString> *self, const QString *element) {
  self->insert(*element);
}

//  qsizetype QSet<QString>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QString(const QSet<QString> *self) {
  return self->size();
}

//  const QString &QSet<QString>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QString *ritual_qset_at_QString(
    const QSet<QString> *self,
    long long index) {
  return new QString(*std::next(self->cbegin(), index));
}

//  QSet<QString>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QString(QSet<QString> *self) {
  delete self;
}

//  The QMetaType of each kind above, as QMetaType::fromType gives it, and
//  its QMetaSequence or QMetaAssociation, as fromContainer gives it
//  (added by hand on 2026-12-06, as MetaTypeExpert writes it for the
//  kinds of a class): Qt knows such a type by its name only once
//  something has registered it.

//  the QMetaType of QSet<QString>
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QString() {
  return new QMetaType(QMetaType::fromType<QSet<QString>>());
}

//  the QMetaSequence of QSet<QString>
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QString() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QString>>());
}

//  the QMetaAssociation of QSet<QString>, as QMetaAssociation::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_qset_meta_association_QString() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QString>>());
}
