//  Written by dev_tooling.RitualGenerator from the records of
//  QtLottie/6.12.0/QtLottie/private/qlottiefreeformshape_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtLottie/QtLottie>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLottie/private/qlottiefreeformshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QLottieFreeFormShape::VertexInfo::VertexInfo()
extern "C" Q_DECL_EXPORT
QLottieFreeFormShape::VertexInfo *ritual_ZN20QLottieFreeFormShape10VertexInfoC1Ev() {
  return new QLottieFreeFormShape::VertexInfo();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QLottieFreeFormShape::VertexInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QLottieFreeFormShape::VertexInfo> *ritual_list_make_QLottieFreeFormShape__VertexInfo() {
  return new QList<QLottieFreeFormShape::VertexInfo>();
}

//  void QList<QLottieFreeFormShape::VertexInfo>::append(const
//      QLottieFreeFormShape::VertexInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLottieFreeFormShape__VertexInfo(
    QList<QLottieFreeFormShape::VertexInfo> *self,
    const QLottieFreeFormShape::VertexInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QLottieFreeFormShape::VertexInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLottieFreeFormShape__VertexInfo(
    const QList<QLottieFreeFormShape::VertexInfo> *self) {
  return self->size();
}

//  const QLottieFreeFormShape::VertexInfo
//      &QList<QLottieFreeFormShape::VertexInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLottieFreeFormShape::VertexInfo *ritual_list_at_QLottieFreeFormShape__VertexInfo(
    const QList<QLottieFreeFormShape::VertexInfo> *self,
    long long index) {
  return new QLottieFreeFormShape::VertexInfo(self->at(index));
}

//  QList<QLottieFreeFormShape::VertexInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLottieFreeFormShape__VertexInfo(
    QList<QLottieFreeFormShape::VertexInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QLottieFreeFormShape::VertexInfo::~VertexInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QLottieFreeFormShape10VertexInfoD1Ev(
    QLottieFreeFormShape::VertexInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLottieFreeFormShape::VertexInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLottieFreeFormShape_VertexInfo() {
  return new QMetaType(QMetaType::fromType<QLottieFreeFormShape::VertexInfo>());
}

//  the QMetaType of QList<QLottieFreeFormShape::VertexInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLottieFreeFormShape__VertexInfo() {
  return new QMetaType(QMetaType::fromType<QList<QLottieFreeFormShape::VertexInfo>>());
}

//  the QMetaSequence of QList<QLottieFreeFormShape::VertexInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLottieFreeFormShape__VertexInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLottieFreeFormShape::VertexInfo>>());
}
