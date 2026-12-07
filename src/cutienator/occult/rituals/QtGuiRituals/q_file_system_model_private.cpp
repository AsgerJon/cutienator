//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfilesystemmodel_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(filesystemmodel)
#if QT_CONFIG(filesystemmodel)
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(filesystemmodel)
#include <QtGui/qfilesystemmodel.h>
#endif
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfilesystemmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qstring.h>
#include <QtCore/qfileinfo.h>
#include <QtGui/qicon.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QFileSystemModelPrivate that Python can take functions over in. Every QFileSystemModelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef void (*CuteQFileSystemModelPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQFileSystemModelPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQFileSystemModelPrivate : public QFileSystemModelPrivate {
public:
  using QFileSystemModelPrivate::QFileSystemModelPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK25QAbstractItemModelPrivate24executePendingOperationsEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModelPrivate::executePendingOperations() const
  void executePendingOperations() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQFileSystemModelPrivateCall0 call = reinterpret_cast<CuteQFileSystemModelPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QAbstractItemModelPrivate::executePendingOperations();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQFileSystemModelPrivateCall1 call = reinterpret_cast<CuteQFileSystemModelPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QFileSystemModel *QFileSystemModelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QFileSystemModel *ritual_ZN23QFileSystemModelPrivate6q_funcEv(
    QFileSystemModelPrivate *self) {
  return self->q_func();
}

//  const QFileSystemModel *QFileSystemModelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QFileSystemModel *ritual_ZNK23QFileSystemModelPrivate6q_funcEv(
    const QFileSystemModelPrivate *self) {
  return self->q_func();
}

//  QFileSystemModelPrivate::QFileSystemModelPrivate()
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate *ritual_ZN23QFileSystemModelPrivateC1Ev() {
  return new CuteQFileSystemModelPrivate();
}

//  QFileSystemModelPrivate::~QFileSystemModelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivateD1Ev(QFileSystemModelPrivate *self) {
  delete self;
}

//  void QFileSystemModelPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate4initEv(
    QFileSystemModelPrivate *self) {
  self->init();
}

//  bool QFileSystemModelPrivate::isHiddenByFilter(QFileSystemNode
//      *indexNode, const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QFileSystemModelPrivate16isHiddenByFilterEPNS_15QFileSystemNodeERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    QFileSystemModelPrivate::QFileSystemNode *indexNode,
    const QModelIndex *index) {
  return self->isHiddenByFilter(indexNode, *index);
}

//  QFileSystemNode *QFileSystemModelPrivate::node(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate::QFileSystemNode *ritual_ZNK23QFileSystemModelPrivate4nodeERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return self->node(*index);
}

//  QFileSystemNode *QFileSystemModelPrivate::node(const QString &path, bool
//      fetch) const
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate::QFileSystemNode *ritual_ZNK23QFileSystemModelPrivate4nodeERK7QStringb(
    const QFileSystemModelPrivate *self,
    const QString *path,
    bool fetch) {
  return self->node(*path, fetch);
}

//  QModelIndex QFileSystemModelPrivate::index(const QString &path, int
//      column)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN23QFileSystemModelPrivate5indexERK7QStringi(
    QFileSystemModelPrivate *self,
    const QString *path,
    int column) {
  return new QModelIndex(self->index(*path, column));
}

//  QModelIndex QFileSystemModelPrivate::index(const QFileSystemNode *node,
//      int column) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK23QFileSystemModelPrivate5indexEPKNS_15QFileSystemNodeEi(
    const QFileSystemModelPrivate *self,
    const QFileSystemModelPrivate::QFileSystemNode *node,
    int column) {
  return new QModelIndex(self->index(node, column));
}

//  bool QFileSystemModelPrivate::filtersAcceptsNode(const QFileSystemNode
//      *node) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QFileSystemModelPrivate18filtersAcceptsNodeEPKNS_15QFileSystemNodeE(
    const QFileSystemModelPrivate *self,
    const QFileSystemModelPrivate::QFileSystemNode *node) {
  return self->filtersAcceptsNode(node);
}

//  bool QFileSystemModelPrivate::passNameFilters(const QFileSystemNode
//      *node) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QFileSystemModelPrivate15passNameFiltersEPKNS_15QFileSystemNodeE(
    const QFileSystemModelPrivate *self,
    const QFileSystemModelPrivate::QFileSystemNode *node) {
  return self->passNameFilters(node);
}

//  void QFileSystemModelPrivate::removeNode(QFileSystemNode *parentNode,
//      const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate10removeNodeEPNS_15QFileSystemNodeERK7QString(
    QFileSystemModelPrivate *self,
    QFileSystemModelPrivate::QFileSystemNode *parentNode,
    const QString *name) {
  self->removeNode(parentNode, *name);
}

//  QFileSystemNode *QFileSystemModelPrivate::addNode(QFileSystemNode
//      *parentNode, const QString &fileName, const QFileInfo &info)
extern "C" Q_DECL_EXPORT
QFileSystemModelPrivate::QFileSystemNode *ritual_ZN23QFileSystemModelPrivate7addNodeEPNS_15QFileSystemNodeERK7QStringRK9QFileInfo(
    QFileSystemModelPrivate *self,
    QFileSystemModelPrivate::QFileSystemNode *parentNode,
    const QString *fileName,
    const QFileInfo *info) {
  return self->addNode(parentNode, *fileName, *info);
}

//  void QFileSystemModelPrivate::addVisibleFiles(QFileSystemNode
//      *parentNode, const QStringList &newFiles)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate15addVisibleFilesEPNS_15QFileSystemNodeERK5QListI7QStringE(
    QFileSystemModelPrivate *self,
    QFileSystemModelPrivate::QFileSystemNode *parentNode,
    const QList<QString> *newFiles) {
  self->addVisibleFiles(parentNode, *newFiles);
}

//  void QFileSystemModelPrivate::removeVisibleFile(QFileSystemNode
//      *parentNode, int visibleLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate17removeVisibleFileEPNS_15QFileSystemNodeEi(
    QFileSystemModelPrivate *self,
    QFileSystemModelPrivate::QFileSystemNode *parentNode,
    int visibleLocation) {
  self->removeVisibleFile(parentNode, visibleLocation);
}

//  void QFileSystemModelPrivate::sortChildren(int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate12sortChildrenEiRK11QModelIndex(
    QFileSystemModelPrivate *self,
    int column,
    const QModelIndex *parent) {
  self->sortChildren(column, *parent);
}

//  int QFileSystemModelPrivate::translateVisibleLocation(QFileSystemNode
//      *parent, int row) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QFileSystemModelPrivate24translateVisibleLocationEPNS_15QFileSystemNodeEi(
    const QFileSystemModelPrivate *self,
    QFileSystemModelPrivate::QFileSystemNode *parent,
    int row) {
  return self->translateVisibleLocation(parent, row);
}

//  QString QFileSystemModelPrivate::myComputer()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QFileSystemModelPrivate10myComputerEv() {
  return new QString(QFileSystemModelPrivate::myComputer());
}

//  void QFileSystemModelPrivate::delayedSort()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate11delayedSortEv(
    QFileSystemModelPrivate *self) {
  self->delayedSort();
}

//  QIcon QFileSystemModelPrivate::icon(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK23QFileSystemModelPrivate4iconERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QIcon(self->icon(*index));
}

//  QString QFileSystemModelPrivate::name(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QFileSystemModelPrivate4nameERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QString(self->name(*index));
}

//  QString QFileSystemModelPrivate::displayName(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QFileSystemModelPrivate11displayNameERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QString(self->displayName(*index));
}

//  QString QFileSystemModelPrivate::filePath(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QFileSystemModelPrivate8filePathERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QString(self->filePath(*index));
}

//  QString QFileSystemModelPrivate::size(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QFileSystemModelPrivate4sizeERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QString(self->size(*index));
}

//  QString QFileSystemModelPrivate::size(qint64 bytes)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QFileSystemModelPrivate4sizeEx(qint64 bytes) {
  return new QString(QFileSystemModelPrivate::size(bytes));
}

//  QString QFileSystemModelPrivate::type(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QFileSystemModelPrivate4typeERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QString(self->type(*index));
}

//  QString QFileSystemModelPrivate::time(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QFileSystemModelPrivate4timeERK11QModelIndex(
    const QFileSystemModelPrivate *self,
    const QModelIndex *index) {
  return new QString(self->time(*index));
}

//  void QFileSystemModelPrivate::directoryChanged(const QString &directory,
//      const QStringList &list)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate16directoryChangedERK7QStringRK5QListIS0_E(
    QFileSystemModelPrivate *self,
    const QString *directory,
    const QList<QString> *list) {
  self->directoryChanged(*directory, *list);
}

//  void QFileSystemModelPrivate::performDelayedSort()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate18performDelayedSortEv(
    QFileSystemModelPrivate *self) {
  self->performDelayedSort();
}

//  void QFileSystemModelPrivate::fileSystemChanged(const QString &path,
//      const QList<std::pair<QString, QFileInfo>> &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate17fileSystemChangedERK7QStringRK5QListISt4pairIS0_9QFileInfoEE(
    QFileSystemModelPrivate *self,
    const QString *path,
    const QList<std::pair<QString, QFileInfo>> *a1) {
  self->fileSystemChanged(*path, *a1);
}

//  void QFileSystemModelPrivate::resolvedName(const QString &fileName, const
//      QString &resolvedName)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate12resolvedNameERK7QStringS2_(
    QFileSystemModelPrivate *self,
    const QString *fileName,
    const QString *resolvedName) {
  self->resolvedName(*fileName, *resolvedName);
}

#if QT_CONFIG(regularexpression)
//  void QFileSystemModelPrivate::rebuildNameFilterRegexps()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFileSystemModelPrivate24rebuildNameFilterRegexpsEv(
    QFileSystemModelPrivate *self) {
  self->rebuildNameFilterRegexps();
}
#endif  // QT_CONFIG(regularexpression)

//  a Python function taken by a CuteQFileSystemModelPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileSystemModelPrivate(
    QFileSystemModelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileSystemModelPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(filesystemmodel)
#endif  // QT_CONFIG(filesystemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filesystemmodel)
#if QT_CONFIG(filesystemmodel)
#include <QtCore/qdir.h>

//  reads the data member QDir QFileSystemModelPrivate::rootDir
extern "C" Q_DECL_EXPORT
QDir *ritual_get_23QFileSystemModelPrivate7rootDir(
    QFileSystemModelPrivate *self) {
  return &self->rootDir;
}

//  writes the data member QDir QFileSystemModelPrivate::rootDir
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate7rootDir(
    QFileSystemModelPrivate *self,
    const QDir *value) {
  self->rootDir = *value;
}

#if QT_CONFIG(regularexpression)
//  reads the data member QStringList QFileSystemModelPrivate::nameFilters
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QFileSystemModelPrivate11nameFilters(
    QFileSystemModelPrivate *self) {
  return &self->nameFilters;
}
#endif  // QT_CONFIG(regularexpression)

#if QT_CONFIG(regularexpression)
//  writes the data member QStringList QFileSystemModelPrivate::nameFilters
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate11nameFilters(
    QFileSystemModelPrivate *self,
    const QList<QString> *value) {
  self->nameFilters = *value;
}
#endif  // QT_CONFIG(regularexpression)

//  reads the data member QList<Fetching> QFileSystemModelPrivate::toFetch
extern "C" Q_DECL_EXPORT
QList<QFileSystemModelPrivate::Fetching> *ritual_get_23QFileSystemModelPrivate7toFetch(
    QFileSystemModelPrivate *self) {
  return &self->toFetch;
}

//  writes the data member QList<Fetching> QFileSystemModelPrivate::toFetch
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate7toFetch(
    QFileSystemModelPrivate *self,
    const QList<QFileSystemModelPrivate::Fetching> *value) {
  self->toFetch = *value;
}

//  reads the data member QDir::Filters QFileSystemModelPrivate::filters
extern "C" Q_DECL_EXPORT
int ritual_get_23QFileSystemModelPrivate7filters(
    QFileSystemModelPrivate *self) {
  return static_cast<int>(self->filters.toInt());
}

//  writes the data member QDir::Filters QFileSystemModelPrivate::filters
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate7filters(
    QFileSystemModelPrivate *self,
    int value) {
  self->filters = QFlags<QDir::Filter>::fromInt(value);
}

//  reads the data member int QFileSystemModelPrivate::sortColumn
extern "C" Q_DECL_EXPORT
int ritual_get_23QFileSystemModelPrivate10sortColumn(
    QFileSystemModelPrivate *self) {
  return self->sortColumn;
}

//  writes the data member int QFileSystemModelPrivate::sortColumn
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate10sortColumn(
    QFileSystemModelPrivate *self,
    int value) {
  self->sortColumn = value;
}

//  reads the data member Qt::SortOrder QFileSystemModelPrivate::sortOrder
extern "C" Q_DECL_EXPORT
Qt::SortOrder ritual_get_23QFileSystemModelPrivate9sortOrder(
    QFileSystemModelPrivate *self) {
  return self->sortOrder;
}

//  writes the data member Qt::SortOrder QFileSystemModelPrivate::sortOrder
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate9sortOrder(
    QFileSystemModelPrivate *self,
    Qt::SortOrder value) {
  self->sortOrder = value;
}

//  reads the data member bool QFileSystemModelPrivate::forceSort
extern "C" Q_DECL_EXPORT
bool ritual_get_23QFileSystemModelPrivate9forceSort(
    QFileSystemModelPrivate *self) {
  return self->forceSort;
}

//  writes the data member bool QFileSystemModelPrivate::forceSort
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate9forceSort(
    QFileSystemModelPrivate *self,
    bool value) {
  self->forceSort = value;
}

//  reads the data member bool QFileSystemModelPrivate::readOnly
extern "C" Q_DECL_EXPORT
bool ritual_get_23QFileSystemModelPrivate8readOnly(
    QFileSystemModelPrivate *self) {
  return self->readOnly;
}

//  writes the data member bool QFileSystemModelPrivate::readOnly
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate8readOnly(
    QFileSystemModelPrivate *self,
    bool value) {
  self->readOnly = value;
}

//  reads the data member bool QFileSystemModelPrivate::setRootPath
extern "C" Q_DECL_EXPORT
bool ritual_get_23QFileSystemModelPrivate11setRootPath(
    QFileSystemModelPrivate *self) {
  return self->setRootPath;
}

//  writes the data member bool QFileSystemModelPrivate::setRootPath
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate11setRootPath(
    QFileSystemModelPrivate *self,
    bool value) {
  self->setRootPath = value;
}

//  reads the data member bool QFileSystemModelPrivate::nameFilterDisables
extern "C" Q_DECL_EXPORT
bool ritual_get_23QFileSystemModelPrivate18nameFilterDisables(
    QFileSystemModelPrivate *self) {
  return self->nameFilterDisables;
}

//  writes the data member bool QFileSystemModelPrivate::nameFilterDisables
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate18nameFilterDisables(
    QFileSystemModelPrivate *self,
    bool value) {
  self->nameFilterDisables = value;
}

//  reads the data member bool QFileSystemModelPrivate::disableRecursiveSort
extern "C" Q_DECL_EXPORT
bool ritual_get_23QFileSystemModelPrivate20disableRecursiveSort(
    QFileSystemModelPrivate *self) {
  return self->disableRecursiveSort;
}

//  writes the data member bool QFileSystemModelPrivate::disableRecursiveSort
extern "C" Q_DECL_EXPORT
void ritual_set_23QFileSystemModelPrivate20disableRecursiveSort(
    QFileSystemModelPrivate *self,
    bool value) {
  self->disableRecursiveSort = value;
}

#endif  // QT_CONFIG(filesystemmodel)
#endif  // QT_CONFIG(filesystemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filesystemmodel)
#if QT_CONFIG(filesystemmodel)

//  the QMetaType of QFileSystemModelPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSystemModelPrivate() {
  return new QMetaType(QMetaType::fromType<QFileSystemModelPrivate>());
}

#endif  // QT_CONFIG(filesystemmodel)
#endif  // QT_CONFIG(filesystemmodel)
