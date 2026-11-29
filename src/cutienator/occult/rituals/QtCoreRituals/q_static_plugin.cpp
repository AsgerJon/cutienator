//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qplugin.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qplugin.h>
#include <QtCore/qjsonobject.h>
#include <QtCore/qlist.h>

//  QStaticPlugin::QStaticPlugin(QtPluginInstanceFunction i,
//      QtPluginMetaDataFunction m)
extern "C" Q_DECL_EXPORT
QStaticPlugin *ritual_ZN13QStaticPluginC1EPFP7QObjectvEPF15QPluginMetaDatavE(
    void *i,
    void *m) {
  return new QStaticPlugin(
      reinterpret_cast<QtPluginInstanceFunction>(i),
      reinterpret_cast<QtPluginMetaDataFunction>(m));
}

//  QJsonObject QStaticPlugin::metaData() const
extern "C" Q_DECL_EXPORT
QJsonObject *ritual_ZNK13QStaticPlugin8metaDataEv(
    const QStaticPlugin *self) {
  return new QJsonObject(self->metaData());
}

//  QStaticPlugin::~QStaticPlugin()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStaticPluginD1Ev(QStaticPlugin *self) {
  delete self;
}

//  QList<QStaticPlugin>::QList()
extern "C" Q_DECL_EXPORT
QList<QStaticPlugin> *ritual_list_make_QStaticPlugin() {
  return new QList<QStaticPlugin>();
}

//  void QList<QStaticPlugin>::append(const QStaticPlugin &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStaticPlugin(
    QList<QStaticPlugin> *self,
    const QStaticPlugin *element) {
  self->append(*element);
}

//  qsizetype QList<QStaticPlugin>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStaticPlugin(const QList<QStaticPlugin> *self) {
  return self->size();
}

//  const QStaticPlugin &QList<QStaticPlugin>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStaticPlugin *ritual_list_at_QStaticPlugin(
    const QList<QStaticPlugin> *self,
    long long index) {
  return new QStaticPlugin(self->at(index));
}

//  QList<QStaticPlugin>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStaticPlugin(QList<QStaticPlugin> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QStaticPlugin::QStaticPlugin(const QStaticPlugin &other)
extern "C" Q_DECL_EXPORT
QStaticPlugin *ritual_ZN13QStaticPluginC1ERKS_(const QStaticPlugin *other) {
  return new QStaticPlugin(*other);
}

//  reads the data member QtPluginInstanceFunction QStaticPlugin::instance
extern "C" Q_DECL_EXPORT
void *ritual_get_13QStaticPlugin8instance(QStaticPlugin *self) {
  return reinterpret_cast<void *>(self->instance);
}

//  writes the data member QtPluginInstanceFunction QStaticPlugin::instance
extern "C" Q_DECL_EXPORT
void ritual_set_13QStaticPlugin8instance(QStaticPlugin *self, void *value) {
  self->instance = reinterpret_cast<QtPluginInstanceFunction>(value);
}

//  reads the data member qsizetype QStaticPlugin::rawMetaDataSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QStaticPlugin15rawMetaDataSize(QStaticPlugin *self) {
  return self->rawMetaDataSize;
}

//  writes the data member qsizetype QStaticPlugin::rawMetaDataSize
extern "C" Q_DECL_EXPORT
void ritual_set_13QStaticPlugin15rawMetaDataSize(
    QStaticPlugin *self,
    qsizetype value) {
  self->rawMetaDataSize = value;
}

//  reads the data member const void * QStaticPlugin::rawMetaData
extern "C" Q_DECL_EXPORT
const void *ritual_get_13QStaticPlugin11rawMetaData(QStaticPlugin *self) {
  return self->rawMetaData;
}

//  writes the data member const void * QStaticPlugin::rawMetaData
extern "C" Q_DECL_EXPORT
void ritual_set_13QStaticPlugin11rawMetaData(
    QStaticPlugin *self,
    const void *value) {
  self->rawMetaData = value;
}
