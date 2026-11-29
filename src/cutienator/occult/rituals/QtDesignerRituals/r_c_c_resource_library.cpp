//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/rcc_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the destructor and
//  'parseCompressionLevel' are left out, with the code taken for them,
//  and so is the line pulling in 'zstd.h': where Qt is built with zstd
//  they call 'ZSTD_freeCCtx' and 'ZSTD_maxCLevel' of zstd, a library
//  outside Qt. Kept as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/rcc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/rcc_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qdiriterator.h>
#include <QtCore/qfile.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qlocale.h>
#include <QtCore/qstack.h>
#include <QtCore/qxmlstream.h>
#include <algorithm>
#if QT_CONFIG(zstd)
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 769, as _ZN18RCCResourceLibrary5resetEv
inline void RCCResourceLibrary::reset()
{
     if (m_root) {
        delete m_root;
        m_root = nullptr;
    }
    m_errorDevice = nullptr;
    m_failedResources.clear();
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1325, as _ZN18RCCResourceLibrary28writeMangleNamespaceFunctionERK10QByteArray
inline void RCCResourceLibrary::writeMangleNamespaceFunction(const QByteArray &name)
{
    if (m_useNameSpace) {
        writeString("QT_RCC_MANGLE_NAMESPACE(");
        writeByteArray(name);
        writeChar(')');
    } else {
        writeByteArray(name);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 1336, as _ZN18RCCResourceLibrary25writeAddNamespaceFunctionERK10QByteArray
inline void RCCResourceLibrary::writeAddNamespaceFunction(const QByteArray &name)
{
    if (m_useNameSpace) {
        writeString("QT_RCC_PREPEND_NAMESPACE(");
        writeByteArray(name);
        writeChar(')');
    } else {
        writeByteArray(name);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 986, as _ZN18RCCResourceLibrary12writeDecimalEi
inline void RCCResourceLibrary::writeDecimal(int value)
{
    Q_ASSERT(m_format != RCCResourceLibrary::Binary);
    char buf[std::numeric_limits<int>::digits10 + 2];
    int n = snprintf(buf, sizeof(buf), "%d", value);
    write(buf, n);
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 46, as _ZN18RCCResourceLibrary14writeByteArrayERK10QByteArray
inline void RCCResourceLibrary::writeByteArray(const QByteArray &other)
{
    if (m_format == Pass2) {
        m_outDevice->write(other);
    } else {
        m_out.append(other);
    }
}

//  from ../qttools/src/designer/src/lib/shared/rcc.cpp, line 39, as _ZN18RCCResourceLibrary5writeEPKci
inline void RCCResourceLibrary::write(const char *str, int len)
{
    int n = m_out.size();
    m_out.resize(n + len);
    memcpy(m_out.data() + n, str, len);
}
//  -----------------------------------------------------------------------

//  void RCCResourceLibrary::setFormat(Format f)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary9setFormatENS_6FormatE(
    RCCResourceLibrary *self,
    RCCResourceLibrary::Format f) {
  self->setFormat(f);
}

//  Format RCCResourceLibrary::format() const
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::Format ritual_ZNK18RCCResourceLibrary6formatEv(
    const RCCResourceLibrary *self) {
  return self->format();
}

//  void RCCResourceLibrary::setInputFiles(const QStringList &files)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary13setInputFilesERK5QListI7QStringE(
    RCCResourceLibrary *self,
    const QList<QString> *files) {
  self->setInputFiles(*files);
}

//  QStringList RCCResourceLibrary::inputFiles() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18RCCResourceLibrary10inputFilesEv(
    const RCCResourceLibrary *self) {
  return new QList<QString>(self->inputFiles());
}

//  void RCCResourceLibrary::setVerbose(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary10setVerboseEb(
    RCCResourceLibrary *self,
    bool b) {
  self->setVerbose(b);
}

//  bool RCCResourceLibrary::verbose() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18RCCResourceLibrary7verboseEv(
    const RCCResourceLibrary *self) {
  return self->verbose();
}

//  void RCCResourceLibrary::setInitName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary11setInitNameERK7QString(
    RCCResourceLibrary *self,
    const QString *name) {
  self->setInitName(*name);
}

//  QString RCCResourceLibrary::initName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18RCCResourceLibrary8initNameEv(
    const RCCResourceLibrary *self) {
  return new QString(self->initName());
}

//  void RCCResourceLibrary::setOutputName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary13setOutputNameERK7QString(
    RCCResourceLibrary *self,
    const QString *name) {
  self->setOutputName(*name);
}

//  QString RCCResourceLibrary::outputName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18RCCResourceLibrary10outputNameEv(
    const RCCResourceLibrary *self) {
  return new QString(self->outputName());
}

//  void RCCResourceLibrary::setCompressionAlgorithm(CompressionAlgorithm
//      algo)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary23setCompressionAlgorithmENS_20CompressionAlgorithmE(
    RCCResourceLibrary *self,
    RCCResourceLibrary::CompressionAlgorithm algo) {
  self->setCompressionAlgorithm(algo);
}

//  CompressionAlgorithm RCCResourceLibrary::compressionAlgorithm() const
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::CompressionAlgorithm ritual_ZNK18RCCResourceLibrary20compressionAlgorithmEv(
    const RCCResourceLibrary *self) {
  return self->compressionAlgorithm();
}

//  void RCCResourceLibrary::setCompressLevel(int c)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary16setCompressLevelEi(
    RCCResourceLibrary *self,
    int c) {
  self->setCompressLevel(c);
}

//  int RCCResourceLibrary::compressLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18RCCResourceLibrary13compressLevelEv(
    const RCCResourceLibrary *self) {
  return self->compressLevel();
}

//  void RCCResourceLibrary::setCompressThreshold(int t)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary20setCompressThresholdEi(
    RCCResourceLibrary *self,
    int t) {
  self->setCompressThreshold(t);
}

//  int RCCResourceLibrary::compressThreshold() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18RCCResourceLibrary17compressThresholdEv(
    const RCCResourceLibrary *self) {
  return self->compressThreshold();
}

//  void RCCResourceLibrary::setResourceRoot(const QString &root)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary15setResourceRootERK7QString(
    RCCResourceLibrary *self,
    const QString *root) {
  self->setResourceRoot(*root);
}

//  QString RCCResourceLibrary::resourceRoot() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18RCCResourceLibrary12resourceRootEv(
    const RCCResourceLibrary *self) {
  return new QString(self->resourceRoot());
}

//  void RCCResourceLibrary::setUseNameSpace(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary15setUseNameSpaceEb(
    RCCResourceLibrary *self,
    bool v) {
  self->setUseNameSpace(v);
}

//  bool RCCResourceLibrary::useNameSpace() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18RCCResourceLibrary12useNameSpaceEv(
    const RCCResourceLibrary *self) {
  return self->useNameSpace();
}

//  QStringList RCCResourceLibrary::failedResources() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18RCCResourceLibrary15failedResourcesEv(
    const RCCResourceLibrary *self) {
  return new QList<QString>(self->failedResources());
}

//  int RCCResourceLibrary::formatVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18RCCResourceLibrary13formatVersionEv(
    const RCCResourceLibrary *self) {
  return self->formatVersion();
}

//  void RCCResourceLibrary::setNoZstd(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary9setNoZstdEb(
    RCCResourceLibrary *self,
    bool v) {
  self->setNoZstd(v);
}

//  bool RCCResourceLibrary::noZstd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18RCCResourceLibrary6noZstdEv(
    const RCCResourceLibrary *self) {
  return self->noZstd();
}

//  void RCCResourceLibrary::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary5resetEv(RCCResourceLibrary *self) {
  self->reset();
}

//  void RCCResourceLibrary::writeMangleNamespaceFunction(const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary28writeMangleNamespaceFunctionERK10QByteArray(
    RCCResourceLibrary *self,
    const QByteArray *name) {
  self->writeMangleNamespaceFunction(*name);
}

//  void RCCResourceLibrary::writeAddNamespaceFunction(const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary25writeAddNamespaceFunctionERK10QByteArray(
    RCCResourceLibrary *self,
    const QByteArray *name) {
  self->writeAddNamespaceFunction(*name);
}

//  void RCCResourceLibrary::writeDecimal(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary12writeDecimalEi(
    RCCResourceLibrary *self,
    int value) {
  self->writeDecimal(value);
}

//  void RCCResourceLibrary::writeChar(char c)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary9writeCharEc(
    RCCResourceLibrary *self,
    char c) {
  self->writeChar(c);
}

//  void RCCResourceLibrary::writeByteArray(const QByteArray &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary14writeByteArrayERK10QByteArray(
    RCCResourceLibrary *self,
    const QByteArray *a0) {
  self->writeByteArray(*a0);
}

//  void RCCResourceLibrary::write(const char *a0, int len)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary5writeEPKci(
    RCCResourceLibrary *self,
    const char *a0,
    int len) {
  self->write(a0, len);
}

//  void RCCResourceLibrary::writeString(const char *s)
extern "C" Q_DECL_EXPORT
void ritual_ZN18RCCResourceLibrary11writeStringEPKc(
    RCCResourceLibrary *self,
    const char *s) {
  self->writeString(s);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(zstd)
//  reads the data member ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx
extern "C" Q_DECL_EXPORT
ZSTD_CCtx *ritual_get_18RCCResourceLibrary10m_zstdCCtx(
    RCCResourceLibrary *self) {
  return self->m_zstdCCtx;
}
#endif  // QT_CONFIG(zstd)

#if QT_CONFIG(zstd)
//  writes the data member ZSTD_CCtx * RCCResourceLibrary::m_zstdCCtx
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary10m_zstdCCtx(
    RCCResourceLibrary *self,
    ZSTD_CCtx *value) {
  self->m_zstdCCtx = value;
}
#endif  // QT_CONFIG(zstd)

//  reads the data member RCCFileInfo * RCCResourceLibrary::m_root
extern "C" Q_DECL_EXPORT
RCCFileInfo *ritual_get_18RCCResourceLibrary6m_root(
    RCCResourceLibrary *self) {
  return self->m_root;
}

//  writes the data member RCCFileInfo * RCCResourceLibrary::m_root
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary6m_root(
    RCCResourceLibrary *self,
    RCCFileInfo *value) {
  self->m_root = value;
}

//  reads the data member QStringList RCCResourceLibrary::m_fileNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18RCCResourceLibrary11m_fileNames(
    RCCResourceLibrary *self) {
  return &self->m_fileNames;
}

//  writes the data member QStringList RCCResourceLibrary::m_fileNames
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary11m_fileNames(
    RCCResourceLibrary *self,
    const QList<QString> *value) {
  self->m_fileNames = *value;
}

//  reads the data member QString RCCResourceLibrary::m_resourceRoot
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary14m_resourceRoot(
    RCCResourceLibrary *self) {
  return new QString(self->m_resourceRoot);
}

//  writes the data member QString RCCResourceLibrary::m_resourceRoot
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary14m_resourceRoot(
    RCCResourceLibrary *self,
    const QString *value) {
  self->m_resourceRoot = *value;
}

//  reads the data member QString RCCResourceLibrary::m_initName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary10m_initName(
    RCCResourceLibrary *self) {
  return new QString(self->m_initName);
}

//  writes the data member QString RCCResourceLibrary::m_initName
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary10m_initName(
    RCCResourceLibrary *self,
    const QString *value) {
  self->m_initName = *value;
}

//  reads the data member QString RCCResourceLibrary::m_outputName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18RCCResourceLibrary12m_outputName(
    RCCResourceLibrary *self) {
  return new QString(self->m_outputName);
}

//  writes the data member QString RCCResourceLibrary::m_outputName
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary12m_outputName(
    RCCResourceLibrary *self,
    const QString *value) {
  self->m_outputName = *value;
}

//  reads the data member Format RCCResourceLibrary::m_format
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::Format ritual_get_18RCCResourceLibrary8m_format(
    RCCResourceLibrary *self) {
  return self->m_format;
}

//  writes the data member Format RCCResourceLibrary::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary8m_format(
    RCCResourceLibrary *self,
    RCCResourceLibrary::Format value) {
  self->m_format = value;
}

//  reads the data member bool RCCResourceLibrary::m_verbose
extern "C" Q_DECL_EXPORT
bool ritual_get_18RCCResourceLibrary9m_verbose(RCCResourceLibrary *self) {
  return self->m_verbose;
}

//  writes the data member bool RCCResourceLibrary::m_verbose
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary9m_verbose(
    RCCResourceLibrary *self,
    bool value) {
  self->m_verbose = value;
}

//  reads the data member CompressionAlgorithm
//      RCCResourceLibrary::m_compressionAlgo
extern "C" Q_DECL_EXPORT
RCCResourceLibrary::CompressionAlgorithm ritual_get_18RCCResourceLibrary17m_compressionAlgo(
    RCCResourceLibrary *self) {
  return self->m_compressionAlgo;
}

//  writes the data member CompressionAlgorithm
//      RCCResourceLibrary::m_compressionAlgo
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary17m_compressionAlgo(
    RCCResourceLibrary *self,
    RCCResourceLibrary::CompressionAlgorithm value) {
  self->m_compressionAlgo = value;
}

//  reads the data member int RCCResourceLibrary::m_compressLevel
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary15m_compressLevel(
    RCCResourceLibrary *self) {
  return self->m_compressLevel;
}

//  writes the data member int RCCResourceLibrary::m_compressLevel
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary15m_compressLevel(
    RCCResourceLibrary *self,
    int value) {
  self->m_compressLevel = value;
}

//  reads the data member int RCCResourceLibrary::m_compressThreshold
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary19m_compressThreshold(
    RCCResourceLibrary *self) {
  return self->m_compressThreshold;
}

//  writes the data member int RCCResourceLibrary::m_compressThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary19m_compressThreshold(
    RCCResourceLibrary *self,
    int value) {
  self->m_compressThreshold = value;
}

//  reads the data member int RCCResourceLibrary::m_treeOffset
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary12m_treeOffset(RCCResourceLibrary *self) {
  return self->m_treeOffset;
}

//  writes the data member int RCCResourceLibrary::m_treeOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary12m_treeOffset(
    RCCResourceLibrary *self,
    int value) {
  self->m_treeOffset = value;
}

//  reads the data member int RCCResourceLibrary::m_namesOffset
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary13m_namesOffset(
    RCCResourceLibrary *self) {
  return self->m_namesOffset;
}

//  writes the data member int RCCResourceLibrary::m_namesOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary13m_namesOffset(
    RCCResourceLibrary *self,
    int value) {
  self->m_namesOffset = value;
}

//  reads the data member int RCCResourceLibrary::m_dataOffset
extern "C" Q_DECL_EXPORT
int ritual_get_18RCCResourceLibrary12m_dataOffset(RCCResourceLibrary *self) {
  return self->m_dataOffset;
}

//  writes the data member int RCCResourceLibrary::m_dataOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary12m_dataOffset(
    RCCResourceLibrary *self,
    int value) {
  self->m_dataOffset = value;
}

//  reads the data member quint32 RCCResourceLibrary::m_overallFlags
extern "C" Q_DECL_EXPORT
quint32 ritual_get_18RCCResourceLibrary14m_overallFlags(
    RCCResourceLibrary *self) {
  return self->m_overallFlags;
}

//  writes the data member quint32 RCCResourceLibrary::m_overallFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary14m_overallFlags(
    RCCResourceLibrary *self,
    quint32 value) {
  self->m_overallFlags = value;
}

//  reads the data member bool RCCResourceLibrary::m_useNameSpace
extern "C" Q_DECL_EXPORT
bool ritual_get_18RCCResourceLibrary14m_useNameSpace(
    RCCResourceLibrary *self) {
  return self->m_useNameSpace;
}

//  writes the data member bool RCCResourceLibrary::m_useNameSpace
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary14m_useNameSpace(
    RCCResourceLibrary *self,
    bool value) {
  self->m_useNameSpace = value;
}

//  reads the data member QStringList RCCResourceLibrary::m_failedResources
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_18RCCResourceLibrary17m_failedResources(
    RCCResourceLibrary *self) {
  return &self->m_failedResources;
}

//  writes the data member QStringList RCCResourceLibrary::m_failedResources
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary17m_failedResources(
    RCCResourceLibrary *self,
    const QList<QString> *value) {
  self->m_failedResources = *value;
}

//  reads the data member QIODevice * RCCResourceLibrary::m_errorDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_18RCCResourceLibrary13m_errorDevice(
    RCCResourceLibrary *self) {
  return self->m_errorDevice;
}

//  writes the data member QIODevice * RCCResourceLibrary::m_errorDevice
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary13m_errorDevice(
    RCCResourceLibrary *self,
    QIODevice *value) {
  self->m_errorDevice = value;
}

//  reads the data member QIODevice * RCCResourceLibrary::m_outDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_18RCCResourceLibrary11m_outDevice(
    RCCResourceLibrary *self) {
  return self->m_outDevice;
}

//  writes the data member QIODevice * RCCResourceLibrary::m_outDevice
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary11m_outDevice(
    RCCResourceLibrary *self,
    QIODevice *value) {
  self->m_outDevice = value;
}

//  reads the data member QByteArray RCCResourceLibrary::m_out
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18RCCResourceLibrary5m_out(RCCResourceLibrary *self) {
  return &self->m_out;
}

//  writes the data member QByteArray RCCResourceLibrary::m_out
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary5m_out(
    RCCResourceLibrary *self,
    const QByteArray *value) {
  self->m_out = *value;
}

//  reads the data member quint8 RCCResourceLibrary::m_formatVersion
extern "C" Q_DECL_EXPORT
quint8 ritual_get_18RCCResourceLibrary15m_formatVersion(
    RCCResourceLibrary *self) {
  return self->m_formatVersion;
}

//  writes the data member quint8 RCCResourceLibrary::m_formatVersion
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary15m_formatVersion(
    RCCResourceLibrary *self,
    quint8 value) {
  self->m_formatVersion = value;
}

//  reads the data member bool RCCResourceLibrary::m_noZstd
extern "C" Q_DECL_EXPORT
bool ritual_get_18RCCResourceLibrary8m_noZstd(RCCResourceLibrary *self) {
  return self->m_noZstd;
}

//  writes the data member bool RCCResourceLibrary::m_noZstd
extern "C" Q_DECL_EXPORT
void ritual_set_18RCCResourceLibrary8m_noZstd(
    RCCResourceLibrary *self,
    bool value) {
  self->m_noZstd = value;
}

//  a RCCResourceLibrary::ResourceDataFileMap a ritual of RCCResourceLibrary
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_RCCResourceLibrary__RCCResourceLibrary_ResourceDataFileMap(
    RCCResourceLibrary::ResourceDataFileMap *self) {
  delete self;
}
