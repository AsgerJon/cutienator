//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QFontEngine::KernPair::operator<(const KernPair &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine8KernPairltERKS0_(
    const QFontEngine::KernPair *self,
    const QFontEngine::KernPair *other) {
  return self->operator<(*other);
}

//  QFontEngine::KernPair::~KernPair()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine8KernPairD1Ev(QFontEngine::KernPair *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/private/qfixed_p.h>
#include <QtCore/qlist.h>

//  QFontEngine::KernPair::KernPair()
extern "C" Q_DECL_EXPORT
QFontEngine::KernPair *ritual_ZN11QFontEngine8KernPairC1Ev() {
  return new QFontEngine::KernPair();
}

//  QFontEngine::KernPair::KernPair(const QFontEngine::KernPair &other)
extern "C" Q_DECL_EXPORT
QFontEngine::KernPair *ritual_ZN11QFontEngine8KernPairC1ERKS0_(
    const QFontEngine::KernPair *other) {
  return new QFontEngine::KernPair(*other);
}

//  reads the data member uint QFontEngine::KernPair::left_right
extern "C" Q_DECL_EXPORT
uint ritual_get_11QFontEngine8KernPair10left_right(
    QFontEngine::KernPair *self) {
  return self->left_right;
}

//  writes the data member uint QFontEngine::KernPair::left_right
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine8KernPair10left_right(
    QFontEngine::KernPair *self,
    uint value) {
  self->left_right = value;
}

//  reads the data member QFixed QFontEngine::KernPair::adjust
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine8KernPair6adjust(
    QFontEngine::KernPair *self) {
  return &self->adjust;
}

//  writes the data member QFixed QFontEngine::KernPair::adjust
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine8KernPair6adjust(
    QFontEngine::KernPair *self,
    const QFixed *value) {
  self->adjust = *value;
}

//  QList<QFontEngine::KernPair>::QList()
extern "C" Q_DECL_EXPORT
QList<QFontEngine::KernPair> *ritual_list_make_QFontEngine__KernPair() {
  return new QList<QFontEngine::KernPair>();
}

//  void QList<QFontEngine::KernPair>::append(const QFontEngine::KernPair
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFontEngine__KernPair(
    QList<QFontEngine::KernPair> *self,
    const QFontEngine::KernPair *element) {
  self->append(*element);
}

//  qsizetype QList<QFontEngine::KernPair>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFontEngine__KernPair(
    const QList<QFontEngine::KernPair> *self) {
  return self->size();
}

//  const QFontEngine::KernPair &QList<QFontEngine::KernPair>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QFontEngine::KernPair *ritual_list_at_QFontEngine__KernPair(
    const QList<QFontEngine::KernPair> *self,
    long long index) {
  return new QFontEngine::KernPair(self->at(index));
}

//  QList<QFontEngine::KernPair>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFontEngine__KernPair(
    QList<QFontEngine::KernPair> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::KernPair, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_KernPair() {
  return new QMetaType(QMetaType::fromType<QFontEngine::KernPair>());
}

//  the QMetaType of QList<QFontEngine::KernPair>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFontEngine__KernPair() {
  return new QMetaType(QMetaType::fromType<QList<QFontEngine::KernPair>>());
}

//  the QMetaSequence of QList<QFontEngine::KernPair>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFontEngine__KernPair() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFontEngine::KernPair>>());
}
