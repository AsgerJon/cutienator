//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qitemselectionmodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qlist.h>

//  QItemSelection::QItemSelection(const QModelIndex &topLeft, const
//      QModelIndex &bottomRight)
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_ZN14QItemSelectionC1ERK11QModelIndexS2_(
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight) {
  return new QItemSelection(*topLeft, *bottomRight);
}

//  void QItemSelection::select(const QModelIndex &topLeft, const QModelIndex
//      &bottomRight)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QItemSelection6selectERK11QModelIndexS2_(
    QItemSelection *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight) {
  self->select(*topLeft, *bottomRight);
}

//  bool QItemSelection::contains(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QItemSelection8containsERK11QModelIndex(
    const QItemSelection *self,
    const QModelIndex *index) {
  return self->contains(*index);
}

//  QModelIndexList QItemSelection::indexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK14QItemSelection7indexesEv(
    const QItemSelection *self) {
  return new QList<QModelIndex>(self->indexes());
}

//  void QItemSelection::merge(const QItemSelection &other,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QItemSelection5mergeERKS_6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QItemSelection *self,
    const QItemSelection *other,
    int command) {
  self->merge(
      *other,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelection::split(const QItemSelectionRange &range, const
//      QItemSelectionRange &other, QItemSelection *result)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QItemSelection5splitERK19QItemSelectionRangeS2_PS_(
    const QItemSelectionRange *range,
    const QItemSelectionRange *other,
    QItemSelection *result) {
  QItemSelection::split(*range, *other, result);
}

//  QItemSelection::~QItemSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QItemSelectionD1Ev(QItemSelection *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QItemSelection::QItemSelection(const QItemSelection &other)
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_ZN14QItemSelectionC1ERKS_(
    const QItemSelection *other) {
  return new QItemSelection(*other);
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QItemSelection, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemSelection() {
  return new QMetaType(QMetaType::fromType<QItemSelection>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
