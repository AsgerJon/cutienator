//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendererutil_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendererutil_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QSSGRenderPath::QSSGRenderPath()
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_ZN14QSSGRenderPathC1Ev() {
  return new QSSGRenderPath();
}

//  QSSGRenderPath::QSSGRenderPath(const QString &p, const QString
//      &lightmapKey)
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_ZN14QSSGRenderPathC1ERK7QStringS2_(
    const QString *p,
    const QString *lightmapKey) {
  return new QSSGRenderPath(*p, *lightmapKey);
}

//  bool QSSGRenderPath::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSSGRenderPath6isNullEv(const QSSGRenderPath *self) {
  return self->isNull();
}

//  bool QSSGRenderPath::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSSGRenderPath7isEmptyEv(const QSSGRenderPath *self) {
  return self->isEmpty();
}

//  QString QSSGRenderPath::path() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QSSGRenderPath4pathEv(const QSSGRenderPath *self) {
  return new QString(self->path());
}

//  bool operator==(const QSSGRenderPath &p1, const QSSGRenderPath &p2)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK14QSSGRenderPathS1_(
    const QSSGRenderPath *p1,
    const QSSGRenderPath *p2) {
  return operator==(*p1, *p2);
}

//  bool operator!=(const QSSGRenderPath &p1, const QSSGRenderPath &p2)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK14QSSGRenderPathS1_(
    const QSSGRenderPath *p1,
    const QSSGRenderPath *p2) {
  return operator!=(*p1, *p2);
}

//  QSSGRenderPath::~QSSGRenderPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderPathD1Ev(QSSGRenderPath *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderPath::QSSGRenderPath(const QSSGRenderPath &other)
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_ZN14QSSGRenderPathC1ERKS_(
    const QSSGRenderPath *other) {
  return new QSSGRenderPath(*other);
}

//  reads the data member QString QSSGRenderPath::m_path
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QSSGRenderPath6m_path(QSSGRenderPath *self) {
  return new QString(self->m_path);
}

//  writes the data member QString QSSGRenderPath::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderPath6m_path(
    QSSGRenderPath *self,
    const QString *value) {
  self->m_path = *value;
}

//  reads the data member QString QSSGRenderPath::m_lightmapKey
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QSSGRenderPath13m_lightmapKey(QSSGRenderPath *self) {
  return new QString(self->m_lightmapKey);
}

//  writes the data member QString QSSGRenderPath::m_lightmapKey
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderPath13m_lightmapKey(
    QSSGRenderPath *self,
    const QString *value) {
  self->m_lightmapKey = *value;
}

//  reads the data member size_t QSSGRenderPath::m_key
extern "C" Q_DECL_EXPORT
size_t ritual_get_14QSSGRenderPath5m_key(QSSGRenderPath *self) {
  return self->m_key;
}

//  writes the data member size_t QSSGRenderPath::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_14QSSGRenderPath5m_key(QSSGRenderPath *self, size_t value) {
  self->m_key = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGRenderPath>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderPath> *ritual_list_make_QSSGRenderPath() {
  return new QList<QSSGRenderPath>();
}

//  void QList<QSSGRenderPath>::append(const QSSGRenderPath &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderPath(
    QList<QSSGRenderPath> *self,
    const QSSGRenderPath *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGRenderPath>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderPath(
    const QList<QSSGRenderPath> *self) {
  return self->size();
}

//  const QSSGRenderPath &QList<QSSGRenderPath>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderPath *ritual_list_at_QSSGRenderPath(
    const QList<QSSGRenderPath> *self,
    long long index) {
  return new QSSGRenderPath(self->at(index));
}

//  QList<QSSGRenderPath>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderPath(QList<QSSGRenderPath> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderPath, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderPath() {
  return new QMetaType(QMetaType::fromType<QSSGRenderPath>());
}

//  the QMetaType of QList<QSSGRenderPath>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderPath() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderPath>>());
}

//  the QMetaSequence of QList<QSSGRenderPath>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderPath() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderPath>>());
}
