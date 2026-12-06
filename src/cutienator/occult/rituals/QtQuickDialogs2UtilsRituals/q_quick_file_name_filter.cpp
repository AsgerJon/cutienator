//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2Utils/6.12.0/QtQuickDialogs2Utils/private/qquickfilenamefilter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickDialogs2Utils/6.12.0/QtQuickDialogs2Utils/private/qtquickdialogs2utilsglobal_p.h>
#include <QtQuickDialogs2Utils/QtQuickDialogs2Utils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2Utils/6.12.0/QtQuickDialogs2Utils/private/qquickfilenamefilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QSharedPointer>

//  const QMetaObject *QQuickFileNameFilter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickFileNameFilter10metaObjectEv(
    const QQuickFileNameFilter *self) {
  return self->metaObject();
}

//  void *QQuickFileNameFilter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickFileNameFilter11qt_metacastEPKc(
    QQuickFileNameFilter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickFileNameFilter::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickFileNameFilter11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickFileNameFilter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickFileNameFilter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickFileNameFilter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickFileNameFilter::tr(s, c, n));
}

//  QQuickFileNameFilter::QQuickFileNameFilter(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickFileNameFilter *ritual_ZN20QQuickFileNameFilterC1EP7QObject(
    QObject *parent) {
  return new QQuickFileNameFilter(parent);
}

//  int QQuickFileNameFilter::index() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QQuickFileNameFilter5indexEv(
    const QQuickFileNameFilter *self) {
  return self->index();
}

//  void QQuickFileNameFilter::setIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter8setIndexEi(
    QQuickFileNameFilter *self,
    int index) {
  self->setIndex(index);
}

//  QString QQuickFileNameFilter::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQuickFileNameFilter4nameEv(
    const QQuickFileNameFilter *self) {
  return new QString(self->name());
}

//  QStringList QQuickFileNameFilter::extensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK20QQuickFileNameFilter10extensionsEv(
    const QQuickFileNameFilter *self) {
  return new QList<QString>(self->extensions());
}

//  QStringList QQuickFileNameFilter::globs() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK20QQuickFileNameFilter5globsEv(
    const QQuickFileNameFilter *self) {
  return new QList<QString>(self->globs());
}

//  QSharedPointer<QFileDialogOptions> QQuickFileNameFilter::options() const
extern "C" Q_DECL_EXPORT
QSharedPointer<QFileDialogOptions> *ritual_ZNK20QQuickFileNameFilter7optionsEv(
    const QQuickFileNameFilter *self) {
  return new QSharedPointer<QFileDialogOptions>(self->options());
}

//  void QQuickFileNameFilter::setOptions(const
//      QSharedPointer<QFileDialogOptions> &options)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter10setOptionsERK14QSharedPointerI18QFileDialogOptionsE(
    QQuickFileNameFilter *self,
    const QSharedPointer<QFileDialogOptions> *options) {
  self->setOptions(*options);
}

//  void QQuickFileNameFilter::update(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter6updateERK7QString(
    QQuickFileNameFilter *self,
    const QString *filter) {
  self->update(*filter);
}

//  void QQuickFileNameFilter::indexChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter12indexChangedEi(
    QQuickFileNameFilter *self,
    int index) {
  self->indexChanged(index);
}

//  void QQuickFileNameFilter::nameChanged(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter11nameChangedERK7QString(
    QQuickFileNameFilter *self,
    const QString *name) {
  self->nameChanged(*name);
}

//  void QQuickFileNameFilter::extensionsChanged(const QStringList
//      &extensions)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter17extensionsChangedERK5QListI7QStringE(
    QQuickFileNameFilter *self,
    const QList<QString> *extensions) {
  self->extensionsChanged(*extensions);
}

//  void QQuickFileNameFilter::globsChanged(const QStringList &globs)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickFileNameFilter12globsChangedERK5QListI7QStringE(
    QQuickFileNameFilter *self,
    const QList<QString> *globs) {
  self->globsChanged(*globs);
}

//  QStringList QQuickFileNameFilter::nameFilters() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK20QQuickFileNameFilter11nameFiltersEv(
    const QQuickFileNameFilter *self) {
  return new QList<QString>(self->nameFilters());
}

//  QString QQuickFileNameFilter::nameFilter(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQuickFileNameFilter10nameFilterEi(
    const QQuickFileNameFilter *self,
    int index) {
  return new QString(self->nameFilter(index));
}

//  a QSharedPointer<QFileDialogOptions> a ritual of QQuickFileNameFilter
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickFileNameFilter__QSharedPointer_QFileDialogOptions(
    QSharedPointer<QFileDialogOptions> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickFileNameFilter::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_20QQuickFileNameFilter7m_index(QQuickFileNameFilter *self) {
  return self->m_index;
}

//  writes the data member int QQuickFileNameFilter::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickFileNameFilter7m_index(
    QQuickFileNameFilter *self,
    int value) {
  self->m_index = value;
}

//  reads the data member QString QQuickFileNameFilter::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQuickFileNameFilter6m_name(
    QQuickFileNameFilter *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQuickFileNameFilter::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickFileNameFilter6m_name(
    QQuickFileNameFilter *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QStringList QQuickFileNameFilter::m_extensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QQuickFileNameFilter12m_extensions(
    QQuickFileNameFilter *self) {
  return &self->m_extensions;
}

//  writes the data member QStringList QQuickFileNameFilter::m_extensions
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickFileNameFilter12m_extensions(
    QQuickFileNameFilter *self,
    const QList<QString> *value) {
  self->m_extensions = *value;
}

//  reads the data member QStringList QQuickFileNameFilter::m_globs
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QQuickFileNameFilter7m_globs(
    QQuickFileNameFilter *self) {
  return &self->m_globs;
}

//  writes the data member QStringList QQuickFileNameFilter::m_globs
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickFileNameFilter7m_globs(
    QQuickFileNameFilter *self,
    const QList<QString> *value) {
  self->m_globs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/QtGui>
#include <QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h>

//  reads the data member QSharedPointer<QFileDialogOptions>
//      QQuickFileNameFilter::m_options
extern "C" Q_DECL_EXPORT
QSharedPointer<QFileDialogOptions> *ritual_get_20QQuickFileNameFilter9m_options(
    QQuickFileNameFilter *self) {
  return new QSharedPointer<QFileDialogOptions>(self->m_options);
}

//  writes the data member QSharedPointer<QFileDialogOptions>
//      QQuickFileNameFilter::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickFileNameFilter9m_options(
    QQuickFileNameFilter *self,
    const QSharedPointer<QFileDialogOptions> *value) {
  self->m_options = value ? *value : QSharedPointer<QFileDialogOptions>();
}

//  a QSharedPointer<QFileDialogOptions> Python holds (get)
extern "C" Q_DECL_EXPORT
QFileDialogOptions *ritual_get_QQuickFileNameFilter__qsp_QFileDialogOptions(
    QSharedPointer<QFileDialogOptions> *self) {
  return self->get();
}

//  a QSharedPointer<QFileDialogOptions> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QFileDialogOptions> *ritual_share_QQuickFileNameFilter__qsp_QFileDialogOptions(
    QFileDialogOptions *self) {
  return new QSharedPointer<QFileDialogOptions>(self);
}

//  a QSharedPointer<QFileDialogOptions> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickFileNameFilter__qsp_QFileDialogOptions(
    QSharedPointer<QFileDialogOptions> *self) {
  delete self;
}
