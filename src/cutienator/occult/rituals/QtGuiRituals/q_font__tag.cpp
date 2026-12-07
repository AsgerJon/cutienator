//  Written by dev_tooling.RitualGenerator from the records of QtGui/qfont.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtGui/qfont.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qdebug.h>
#include <optional>
#include <QtGui/QFont>
#include <QtCore/QAnyStringView>

//  QFont::Tag::Tag()
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_ZN5QFont3TagC1Ev() {
  return new QFont::Tag();
}

//  bool QFont::Tag::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5QFont3Tag7isValidEv(const QFont::Tag *self) {
  return self->isValid();
}

//  quint32 QFont::Tag::value() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK5QFont3Tag5valueEv(const QFont::Tag *self) {
  return self->value();
}

//  QByteArray QFont::Tag::toString() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK5QFont3Tag8toStringEv(const QFont::Tag *self) {
  return new QByteArray(self->toString());
}

//  std::optional<Tag> QFont::Tag::fromValue(quint32 value)
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_ZN5QFont3Tag9fromValueEj(quint32 value) {
  return [](std::optional<QFont::Tag> given) -> QFont::Tag * {
    return given ? new QFont::Tag(std::move(*given)) : nullptr;
  }(
      QFont::Tag::fromValue(
          value));
}

//  std::optional<Tag> QFont::Tag::fromString(QAnyStringView view)
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_ZN5QFont3Tag10fromStringE14QAnyStringView(
    const QString *view) {
  return [](std::optional<QFont::Tag> given) -> QFont::Tag * {
    return given ? new QFont::Tag(std::move(*given)) : nullptr;
  }(
      QFont::Tag::fromString(
          QAnyStringView(*view)));
}

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &a0, Tag a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamN5QFont3TagE(
    QDataStream *a0,
    const QFont::Tag *a1) {
  return &(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &a0, Tag &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamRN5QFont3TagE(
    QDataStream *a0,
    QFont::Tag *a1) {
  return &(operator>>(*a0, *a1));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, Tag tag)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugN5QFont3TagE(
    const QDebug *debug,
    const QFont::Tag *tag) {
  return new QDebug(operator<<(*debug, *tag));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  bool operator==(const QFont::Tag &lhs, const QFont::Tag &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN5QFont3TagES2_(
    const QFont::Tag *lhs,
    const QFont::Tag *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QFont::Tag &lhs, const QFont::Tag &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN5QFont3TagES2_(
    const QFont::Tag *lhs,
    const QFont::Tag *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const QFont::Tag &lhs, const QFont::Tag &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKN5QFont3TagES2_(
    const QFont::Tag *lhs,
    const QFont::Tag *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const QFont::Tag &lhs, const QFont::Tag &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKN5QFont3TagES2_(
    const QFont::Tag *lhs,
    const QFont::Tag *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const QFont::Tag &lhs, const QFont::Tag &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKN5QFont3TagES2_(
    const QFont::Tag *lhs,
    const QFont::Tag *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const QFont::Tag &lhs, const QFont::Tag &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKN5QFont3TagES2_(
    const QFont::Tag *lhs,
    const QFont::Tag *rhs) {
  return operator>=(*lhs, *rhs);
}

//  QFont::Tag::~Tag()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QFont3TagD1Ev(QFont::Tag *self) {
  delete self;
}

//  a std::optional<QFont::Tag> a ritual of QFont::Tag gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QFont_Tag__std_optional_QFont_Tag(
    std::optional<QFont::Tag> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QFont::Tag::Tag(const QFont::Tag &other)
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_ZN5QFont3TagC1ERKS0_(const QFont::Tag *other) {
  return new QFont::Tag(*other);
}

//  reads the data member quint32 QFont::Tag::m_value
extern "C" Q_DECL_EXPORT
quint32 ritual_get_5QFont3Tag7m_value(QFont::Tag *self) {
  return self->m_value;
}

//  writes the data member quint32 QFont::Tag::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_5QFont3Tag7m_value(QFont::Tag *self, quint32 value) {
  self->m_value = value;
}

//  QList<QFont::Tag>::QList()
extern "C" Q_DECL_EXPORT
QList<QFont::Tag> *ritual_list_make_QFont__Tag() {
  return new QList<QFont::Tag>();
}

//  void QList<QFont::Tag>::append(const QFont::Tag &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFont__Tag(
    QList<QFont::Tag> *self,
    const QFont::Tag *element) {
  self->append(*element);
}

//  qsizetype QList<QFont::Tag>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFont__Tag(const QList<QFont::Tag> *self) {
  return self->size();
}

//  const QFont::Tag &QList<QFont::Tag>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFont::Tag *ritual_list_at_QFont__Tag(
    const QList<QFont::Tag> *self,
    long long index) {
  return new QFont::Tag(self->at(index));
}

//  QList<QFont::Tag>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFont__Tag(QList<QFont::Tag> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFont::Tag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFont_Tag() {
  return new QMetaType(QMetaType::fromType<QFont::Tag>());
}

//  the QMetaType of QList<QFont::Tag>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFont__Tag() {
  return new QMetaType(QMetaType::fromType<QList<QFont::Tag>>());
}

//  the QMetaSequence of QList<QFont::Tag>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFont__Tag() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFont::Tag>>());
}
