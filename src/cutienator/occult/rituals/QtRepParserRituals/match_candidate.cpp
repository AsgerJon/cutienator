//  Written by dev_tooling.RitualGenerator from the records of
//  QtRepParser/qregexparser.h, Qt 6.12.0. Changes made here are lost.
#include <QtRepParser/qregexparser.h>
#include <QtCore/qstring.h>

//  MatchCandidate::MatchCandidate(const QString &n, const QString &t, int i)
extern "C" Q_DECL_EXPORT
MatchCandidate *ritual_ZN14MatchCandidateC1ERK7QStringS2_i(
    const QString *n,
    const QString *t,
    int i) {
  return new MatchCandidate(*n, *t, i);
}

//  MatchCandidate::~MatchCandidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14MatchCandidateD1Ev(MatchCandidate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  MatchCandidate::MatchCandidate(const MatchCandidate &other)
extern "C" Q_DECL_EXPORT
MatchCandidate *ritual_ZN14MatchCandidateC1ERKS_(
    const MatchCandidate *other) {
  return new MatchCandidate(*other);
}

//  reads the data member QString MatchCandidate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_14MatchCandidate4name(MatchCandidate *self) {
  return new QString(self->name);
}

//  writes the data member QString MatchCandidate::name
extern "C" Q_DECL_EXPORT
void ritual_set_14MatchCandidate4name(
    MatchCandidate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QString MatchCandidate::matchText
extern "C" Q_DECL_EXPORT
QString *ritual_get_14MatchCandidate9matchText(MatchCandidate *self) {
  return new QString(self->matchText);
}

//  writes the data member QString MatchCandidate::matchText
extern "C" Q_DECL_EXPORT
void ritual_set_14MatchCandidate9matchText(
    MatchCandidate *self,
    const QString *value) {
  self->matchText = *value;
}

//  reads the data member int MatchCandidate::index
extern "C" Q_DECL_EXPORT
int ritual_get_14MatchCandidate5index(MatchCandidate *self) {
  return self->index;
}

//  writes the data member int MatchCandidate::index
extern "C" Q_DECL_EXPORT
void ritual_set_14MatchCandidate5index(MatchCandidate *self, int value) {
  self->index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of MatchCandidate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_MatchCandidate() {
  return new QMetaType(QMetaType::fromType<MatchCandidate>());
}
