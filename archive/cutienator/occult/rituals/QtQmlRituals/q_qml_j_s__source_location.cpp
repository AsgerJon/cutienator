//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljssourcelocation_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <utility>
#include <QtCore/QStringView>

//  bool QQmlJS::SourceLocation::qSizeTypeCanHoldQuint32()
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJS14SourceLocation23qSizeTypeCanHoldQuint32Ev() {
  return QQmlJS::SourceLocation::qSizeTypeCanHoldQuint32();
}

//  QQmlJS::SourceLocation::SourceLocation(quint32 offset, quint32 length,
//      quint32 line, quint32 column)
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZN6QQmlJS14SourceLocationC1Ejjjj(
    quint32 offset,
    quint32 length,
    quint32 line,
    quint32 column) {
  return new QQmlJS::SourceLocation(offset, length, line, column);
}

//  SourceLocation QQmlJS::SourceLocation::fromQSizeType(qsizetype offset,
//      qsizetype length, qsizetype line, qsizetype column)
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZN6QQmlJS14SourceLocation13fromQSizeTypeExxxx(
    qsizetype offset,
    qsizetype length,
    qsizetype line,
    qsizetype column) {
  return new QQmlJS::SourceLocation(
      QQmlJS::SourceLocation::fromQSizeType(
          offset,
          length,
          line,
          column));
}

//  quint32 QQmlJS::SourceLocation::offsetFrom(QStringView text, quint32
//      line, quint32 column, const SourceLocation &startHint)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN6QQmlJS14SourceLocation10offsetFromE11QStringViewjjRKS0_(
    const QString *text,
    quint32 line,
    quint32 column,
    const QQmlJS::SourceLocation *startHint) {
  return QQmlJS::SourceLocation::offsetFrom(
      QStringView(*text),
      line,
      column,
      *startHint);
}

//  std::pair<quint32, quint32>
//      QQmlJS::SourceLocation::rowAndColumnFrom(QStringView text, quint32
//      offset, const SourceLocation &startHint)
extern "C" Q_DECL_EXPORT
std::pair<quint32, quint32> *ritual_ZN6QQmlJS14SourceLocation16rowAndColumnFromE11QStringViewjRKS0_(
    const QString *text,
    quint32 offset,
    const QQmlJS::SourceLocation *startHint) {
  return new std::pair<quint32, quint32>(
      QQmlJS::SourceLocation::rowAndColumnFrom(
          QStringView(*text),
          offset,
          *startHint));
}

//  bool QQmlJS::SourceLocation::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlJS14SourceLocation7isValidEv(
    const QQmlJS::SourceLocation *self) {
  return self->isValid();
}

//  qsizetype QQmlJS::SourceLocation::begin() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK6QQmlJS14SourceLocation5beginEv(
    const QQmlJS::SourceLocation *self) {
  return self->begin();
}

//  qsizetype QQmlJS::SourceLocation::end() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK6QQmlJS14SourceLocation3endEv(
    const QQmlJS::SourceLocation *self) {
  return self->end();
}

//  SourceLocation QQmlJS::SourceLocation::startZeroLengthLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS14SourceLocation23startZeroLengthLocationEv(
    const QQmlJS::SourceLocation *self) {
  return new QQmlJS::SourceLocation(self->startZeroLengthLocation());
}

//  SourceLocation QQmlJS::SourceLocation::endZeroLengthLocation(QStringView
//      text) const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK6QQmlJS14SourceLocation21endZeroLengthLocationE11QStringView(
    const QQmlJS::SourceLocation *self,
    const QString *text) {
  return new QQmlJS::SourceLocation(
      self->endZeroLengthLocation(
          QStringView(*text)));
}

//  bool operator==(const SourceLocation &a, const SourceLocation &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJSeqERKNS_14SourceLocationES2_(
    const QQmlJS::SourceLocation *a,
    const QQmlJS::SourceLocation *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const SourceLocation &a, const SourceLocation &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlJSneERKNS_14SourceLocationES2_(
    const QQmlJS::SourceLocation *a,
    const QQmlJS::SourceLocation *b) {
  return operator!=(*a, *b);
}

//  QQmlJS::SourceLocation::~SourceLocation()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS14SourceLocationD1Ev(QQmlJS::SourceLocation *self) {
  delete self;
}

//  a std::pair<quint32, quint32> a ritual of QQmlJS::SourceLocation gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJS_SourceLocation__std_pair_quint32_quint32(
    std::pair<quint32, quint32> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QQmlJS::SourceLocation::SourceLocation(const QQmlJS::SourceLocation
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZN6QQmlJS14SourceLocationC1ERKS0_(
    const QQmlJS::SourceLocation *other) {
  return new QQmlJS::SourceLocation(*other);
}

//  reads the data member quint32 QQmlJS::SourceLocation::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation6offset(
    QQmlJS::SourceLocation *self) {
  return self->offset;
}

//  writes the data member quint32 QQmlJS::SourceLocation::offset
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation6offset(
    QQmlJS::SourceLocation *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32 QQmlJS::SourceLocation::length
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation6length(
    QQmlJS::SourceLocation *self) {
  return self->length;
}

//  writes the data member quint32 QQmlJS::SourceLocation::length
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation6length(
    QQmlJS::SourceLocation *self,
    quint32 value) {
  self->length = value;
}

//  reads the data member quint32 QQmlJS::SourceLocation::startLine
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation9startLine(
    QQmlJS::SourceLocation *self) {
  return self->startLine;
}

//  writes the data member quint32 QQmlJS::SourceLocation::startLine
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation9startLine(
    QQmlJS::SourceLocation *self,
    quint32 value) {
  self->startLine = value;
}

//  reads the data member quint32 QQmlJS::SourceLocation::startColumn
extern "C" Q_DECL_EXPORT
quint32 ritual_get_6QQmlJS14SourceLocation11startColumn(
    QQmlJS::SourceLocation *self) {
  return self->startColumn;
}

//  writes the data member quint32 QQmlJS::SourceLocation::startColumn
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS14SourceLocation11startColumn(
    QQmlJS::SourceLocation *self,
    quint32 value) {
  self->startColumn = value;
}

//  QList<QQmlJS::SourceLocation>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJS::SourceLocation> *ritual_list_make_QQmlJS__SourceLocation() {
  return new QList<QQmlJS::SourceLocation>();
}

//  void QList<QQmlJS::SourceLocation>::append(const QQmlJS::SourceLocation
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJS__SourceLocation(
    QList<QQmlJS::SourceLocation> *self,
    const QQmlJS::SourceLocation *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJS::SourceLocation>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJS__SourceLocation(
    const QList<QQmlJS::SourceLocation> *self) {
  return self->size();
}

//  const QQmlJS::SourceLocation &QList<QQmlJS::SourceLocation>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_list_at_QQmlJS__SourceLocation(
    const QList<QQmlJS::SourceLocation> *self,
    long long index) {
  return new QQmlJS::SourceLocation(self->at(index));
}

//  QList<QQmlJS::SourceLocation>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJS__SourceLocation(
    QList<QQmlJS::SourceLocation> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QQmlJS::SourceLocation>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QQmlJS::SourceLocation> *ritual_qset_make_QQmlJS__SourceLocation() {
  return new QSet<QQmlJS::SourceLocation>();
}

//  void QSet<QQmlJS::SourceLocation>::insert(const QQmlJS::SourceLocation
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QQmlJS__SourceLocation(
    QSet<QQmlJS::SourceLocation> *self,
    const QQmlJS::SourceLocation *element) {
  self->insert(*element);
}

//  qsizetype QSet<QQmlJS::SourceLocation>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QQmlJS__SourceLocation(
    const QSet<QQmlJS::SourceLocation> *self) {
  return self->size();
}

//  const QQmlJS::SourceLocation
//      &QSet<QQmlJS::SourceLocation>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_qset_at_QQmlJS__SourceLocation(
    const QSet<QQmlJS::SourceLocation> *self,
    long long index) {
  return new QQmlJS::SourceLocation(*std::next(self->cbegin(), index));
}

//  QSet<QQmlJS::SourceLocation>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QQmlJS__SourceLocation(
    QSet<QQmlJS::SourceLocation> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::SourceLocation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_SourceLocation() {
  return new QMetaType(QMetaType::fromType<QQmlJS::SourceLocation>());
}

//  the QMetaType of QList<QQmlJS::SourceLocation>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJS__SourceLocation() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJS::SourceLocation>>());
}

//  the QMetaSequence of QList<QQmlJS::SourceLocation>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJS__SourceLocation() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJS::SourceLocation>>());
}

//  the QMetaType of QSet<QQmlJS::SourceLocation>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QQmlJS__SourceLocation() {
  return new QMetaType(QMetaType::fromType<QSet<QQmlJS::SourceLocation>>());
}

//  the QMetaSequence of QSet<QQmlJS::SourceLocation>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QQmlJS__SourceLocation() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QQmlJS::SourceLocation>>());
}
