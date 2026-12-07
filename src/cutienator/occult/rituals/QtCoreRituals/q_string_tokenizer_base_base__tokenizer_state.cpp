//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstringtokenizer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstringtokenizer.h>
#include <QtCore/QStringTokenizerBaseBase>

//  bool operator==(tokenizer_state lhs, tokenizer_state rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqN24QStringTokenizerBaseBase15tokenizer_stateES0_(
    const QStringTokenizerBaseBase::tokenizer_state *lhs,
    const QStringTokenizerBaseBase::tokenizer_state *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(tokenizer_state lhs, tokenizer_state rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneN24QStringTokenizerBaseBase15tokenizer_stateES0_(
    const QStringTokenizerBaseBase::tokenizer_state *lhs,
    const QStringTokenizerBaseBase::tokenizer_state *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QStringTokenizerBaseBase::tokenizer_state::tokenizer_state()
extern "C" Q_DECL_EXPORT
QStringTokenizerBaseBase::tokenizer_state *ritual_ZN24QStringTokenizerBaseBase15tokenizer_stateC1Ev() {
  return new QStringTokenizerBaseBase::tokenizer_state();
}

//  reads the data member qsizetype
//      QStringTokenizerBaseBase::tokenizer_state::start
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_24QStringTokenizerBaseBase15tokenizer_state5start(
    QStringTokenizerBaseBase::tokenizer_state *self) {
  return self->start;
}

//  writes the data member qsizetype
//      QStringTokenizerBaseBase::tokenizer_state::start
extern "C" Q_DECL_EXPORT
void ritual_set_24QStringTokenizerBaseBase15tokenizer_state5start(
    QStringTokenizerBaseBase::tokenizer_state *self,
    qsizetype value) {
  self->start = value;
}

//  reads the data member qsizetype
//      QStringTokenizerBaseBase::tokenizer_state::end
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_24QStringTokenizerBaseBase15tokenizer_state3end(
    QStringTokenizerBaseBase::tokenizer_state *self) {
  return self->end;
}

//  writes the data member qsizetype
//      QStringTokenizerBaseBase::tokenizer_state::end
extern "C" Q_DECL_EXPORT
void ritual_set_24QStringTokenizerBaseBase15tokenizer_state3end(
    QStringTokenizerBaseBase::tokenizer_state *self,
    qsizetype value) {
  self->end = value;
}

//  reads the data member qsizetype
//      QStringTokenizerBaseBase::tokenizer_state::extra
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_24QStringTokenizerBaseBase15tokenizer_state5extra(
    QStringTokenizerBaseBase::tokenizer_state *self) {
  return self->extra;
}

//  writes the data member qsizetype
//      QStringTokenizerBaseBase::tokenizer_state::extra
extern "C" Q_DECL_EXPORT
void ritual_set_24QStringTokenizerBaseBase15tokenizer_state5extra(
    QStringTokenizerBaseBase::tokenizer_state *self,
    qsizetype value) {
  self->extra = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStringTokenizerBaseBase::tokenizer_state::~tokenizer_state()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QStringTokenizerBaseBase15tokenizer_stateD1Ev(
    QStringTokenizerBaseBase::tokenizer_state *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStringTokenizerBaseBase::tokenizer_state, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringTokenizerBaseBase_tokenizer_state() {
  return new QMetaType(QMetaType::fromType<QStringTokenizerBaseBase::tokenizer_state>());
}
