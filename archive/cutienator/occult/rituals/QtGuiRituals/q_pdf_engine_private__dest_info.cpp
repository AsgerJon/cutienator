//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpdf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  QPdfEnginePrivate::DestInfo::DestInfo()
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::DestInfo *ritual_ZN17QPdfEnginePrivate8DestInfoC1Ev() {
  return new QPdfEnginePrivate::DestInfo();
}

//  reads the data member QString QPdfEnginePrivate::DestInfo::anchor
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate8DestInfo6anchor(
    QPdfEnginePrivate::DestInfo *self) {
  return new QString(self->anchor);
}

//  writes the data member QString QPdfEnginePrivate::DestInfo::anchor
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8DestInfo6anchor(
    QPdfEnginePrivate::DestInfo *self,
    const QString *value) {
  self->anchor = *value;
}

//  reads the data member uint QPdfEnginePrivate::DestInfo::pageObj
extern "C" Q_DECL_EXPORT
uint ritual_get_17QPdfEnginePrivate8DestInfo7pageObj(
    QPdfEnginePrivate::DestInfo *self) {
  return self->pageObj;
}

//  writes the data member uint QPdfEnginePrivate::DestInfo::pageObj
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8DestInfo7pageObj(
    QPdfEnginePrivate::DestInfo *self,
    uint value) {
  self->pageObj = value;
}

//  reads the data member QPointF QPdfEnginePrivate::DestInfo::coords
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_17QPdfEnginePrivate8DestInfo6coords(
    QPdfEnginePrivate::DestInfo *self) {
  return &self->coords;
}

//  writes the data member QPointF QPdfEnginePrivate::DestInfo::coords
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8DestInfo6coords(
    QPdfEnginePrivate::DestInfo *self,
    const QPointF *value) {
  self->coords = *value;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_PDF)

//  QList<QPdfEnginePrivate::DestInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QPdfEnginePrivate::DestInfo> *ritual_list_make_QPdfEnginePrivate__DestInfo() {
  return new QList<QPdfEnginePrivate::DestInfo>();
}

//  void QList<QPdfEnginePrivate::DestInfo>::append(const
//      QPdfEnginePrivate::DestInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPdfEnginePrivate__DestInfo(
    QList<QPdfEnginePrivate::DestInfo> *self,
    const QPdfEnginePrivate::DestInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QPdfEnginePrivate::DestInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPdfEnginePrivate__DestInfo(
    const QList<QPdfEnginePrivate::DestInfo> *self) {
  return self->size();
}

//  const QPdfEnginePrivate::DestInfo
//      &QList<QPdfEnginePrivate::DestInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::DestInfo *ritual_list_at_QPdfEnginePrivate__DestInfo(
    const QList<QPdfEnginePrivate::DestInfo> *self,
    long long index) {
  return new QPdfEnginePrivate::DestInfo(self->at(index));
}

//  QList<QPdfEnginePrivate::DestInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPdfEnginePrivate__DestInfo(
    QList<QPdfEnginePrivate::DestInfo> *self) {
  delete self;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_PDF)

//  QPdfEnginePrivate::DestInfo::~DestInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate8DestInfoD1Ev(
    QPdfEnginePrivate::DestInfo *self) {
  delete self;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PDF)

//  the QMetaType of QPdfEnginePrivate::DestInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfEnginePrivate_DestInfo() {
  return new QMetaType(QMetaType::fromType<QPdfEnginePrivate::DestInfo>());
}

//  the QMetaType of QList<QPdfEnginePrivate::DestInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPdfEnginePrivate__DestInfo() {
  return new QMetaType(QMetaType::fromType<QList<QPdfEnginePrivate::DestInfo>>());
}

//  the QMetaSequence of QList<QPdfEnginePrivate::DestInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPdfEnginePrivate__DestInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPdfEnginePrivate::DestInfo>>());
}

#endif  // !defined(QT_NO_PDF)
