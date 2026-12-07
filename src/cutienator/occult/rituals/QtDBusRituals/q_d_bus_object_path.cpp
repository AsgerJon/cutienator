//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbusextratypes.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbusextratypes.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QDBusObjectPath::QDBusObjectPath()
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZN15QDBusObjectPathC1Ev() {
  return new QDBusObjectPath();
}

//  QDBusObjectPath::QDBusObjectPath(const char *path)
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZN15QDBusObjectPathC1EPKc(const char *path) {
  return new QDBusObjectPath(path);
}

//  QDBusObjectPath::QDBusObjectPath(QLatin1StringView path)
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZN15QDBusObjectPathC1E13QLatin1String(
    const QLatin1String *path) {
  return new QDBusObjectPath(*path);
}

//  QDBusObjectPath::QDBusObjectPath(const QString &path)
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZN15QDBusObjectPathC1ERK7QString(
    const QString *path) {
  return new QDBusObjectPath(*path);
}

//  QDBusObjectPath::QDBusObjectPath(QString &&p)
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZN15QDBusObjectPathC1EO7QString(QString *p) {
  return new QDBusObjectPath(std::move(*p));
}

//  void QDBusObjectPath::swap(QDBusObjectPath &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusObjectPath4swapERS_(
    QDBusObjectPath *self,
    QDBusObjectPath *other) {
  self->swap(*other);
}

//  void QDBusObjectPath::setPath(const QString &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusObjectPath7setPathERK7QString(
    QDBusObjectPath *self,
    const QString *path) {
  self->setPath(*path);
}

//  QString QDBusObjectPath::path() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QDBusObjectPath4pathEv(const QDBusObjectPath *self) {
  return new QString(self->path());
}

//  QVariant QDBusObjectPath::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QDBusObjectPathcv8QVariantEv(
    const QDBusObjectPath *self) {
  return new QVariant(self->operator QVariant());
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug a0, const QDBusObjectPath &a1)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK15QDBusObjectPath(
    const QDebug *a0,
    const QDBusObjectPath *a1) {
  return new QDebug(operator<<(*a0, *a1));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  void QDBusObjectPath::doCheck()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusObjectPath7doCheckEv(QDBusObjectPath *self) {
  self->doCheck();
}

//  QDBusObjectPath::~QDBusObjectPath()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDBusObjectPathD1Ev(QDBusObjectPath *self) {
  delete self;
}

//  QList<QDBusObjectPath>::QList()
extern "C" Q_DECL_EXPORT
QList<QDBusObjectPath> *ritual_list_make_QDBusObjectPath() {
  return new QList<QDBusObjectPath>();
}

//  void QList<QDBusObjectPath>::append(const QDBusObjectPath &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDBusObjectPath(
    QList<QDBusObjectPath> *self,
    const QDBusObjectPath *element) {
  self->append(*element);
}

//  qsizetype QList<QDBusObjectPath>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDBusObjectPath(
    const QList<QDBusObjectPath> *self) {
  return self->size();
}

//  const QDBusObjectPath &QList<QDBusObjectPath>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_list_at_QDBusObjectPath(
    const QList<QDBusObjectPath> *self,
    long long index) {
  return new QDBusObjectPath(self->at(index));
}

//  QList<QDBusObjectPath>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDBusObjectPath(QList<QDBusObjectPath> *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  QDBusObjectPath::QDBusObjectPath(const QDBusObjectPath &other)
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZN15QDBusObjectPathC1ERKS_(
    const QDBusObjectPath *other) {
  return new QDBusObjectPath(*other);
}

//  reads the data member QString QDBusObjectPath::m_path
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QDBusObjectPath6m_path(QDBusObjectPath *self) {
  return new QString(self->m_path);
}

//  writes the data member QString QDBusObjectPath::m_path
extern "C" Q_DECL_EXPORT
void ritual_set_15QDBusObjectPath6m_path(
    QDBusObjectPath *self,
    const QString *value) {
  self->m_path = *value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  the QMetaType of QDBusObjectPath, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusObjectPath() {
  return new QMetaType(QMetaType::fromType<QDBusObjectPath>());
}

//  the QMetaType of QList<QDBusObjectPath>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDBusObjectPath() {
  return new QMetaType(QMetaType::fromType<QList<QDBusObjectPath>>());
}

//  the QMetaSequence of QList<QDBusObjectPath>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDBusObjectPath() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDBusObjectPath>>());
}

#endif  // !defined(QT_NO_DBUS)
