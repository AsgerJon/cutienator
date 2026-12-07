//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlstatemachine_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-25: added by hand, rituals for functions the generator
//  leaves out: 1. Kept as it is when the generator runs again.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlstatemachine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlStateMachinePrivate::HistoryContent::HistoryContent()
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::HistoryContent *ritual_ZN25QScxmlStateMachinePrivate14HistoryContentC1Ev() {
  return new QScxmlStateMachinePrivate::HistoryContent();
}

//  int QScxmlStateMachinePrivate::HistoryContent::value(int idx) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QScxmlStateMachinePrivate14HistoryContent5valueEi(
    const QScxmlStateMachinePrivate::HistoryContent *self,
    int idx) {
  return self->value(idx);
}

//  QScxmlStateMachinePrivate::HistoryContent::~HistoryContent()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate14HistoryContentD1Ev(
    QScxmlStateMachinePrivate::HistoryContent *self) {
  delete self;
}

//  int &QScxmlStateMachinePrivate::HistoryContent::operator[](int idx)
extern "C" Q_DECL_EXPORT
int *ritual_ZN25QScxmlStateMachinePrivate14HistoryContentixEi(
    QScxmlStateMachinePrivate::HistoryContent *self,
    int idx) {
  return &((*self)[idx]);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlStateMachinePrivate::HistoryContent::HistoryContent(const
//      QScxmlStateMachinePrivate::HistoryContent &other)
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::HistoryContent *ritual_ZN25QScxmlStateMachinePrivate14HistoryContentC1ERKS0_(
    const QScxmlStateMachinePrivate::HistoryContent *other) {
  return new QScxmlStateMachinePrivate::HistoryContent(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<int, int>
//      QScxmlStateMachinePrivate::HistoryContent::storage
extern "C" Q_DECL_EXPORT
QHash<int, int> *ritual_get_25QScxmlStateMachinePrivate14HistoryContent7storage(
    QScxmlStateMachinePrivate::HistoryContent *self) {
  return &self->storage;
}

//  writes the data member QHash<int, int>
//      QScxmlStateMachinePrivate::HistoryContent::storage
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate14HistoryContent7storage(
    QScxmlStateMachinePrivate::HistoryContent *self,
    const QHash<int, int> *value) {
  self->storage = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlStateMachinePrivate::HistoryContent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlStateMachinePrivate_HistoryContent() {
  return new QMetaType(QMetaType::fromType<QScxmlStateMachinePrivate::HistoryContent>());
}
